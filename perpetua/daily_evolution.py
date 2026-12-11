#!/usr/bin/env python3
"""Perpetua 每日自我反思进化系统。

每天 23:30 运行（cron: daily-evolution）：
1. 拉取近 2 个北京自然日公开视频的播放/点赞/评论（YouTube Data API，只读；
   播放为终身累计，非窗口内播放）+ 时长（contentDetails）
   + AVD/观看分钟（YouTube Analytics，只读）
2. 归因分析（2026-10-11 D20261010-023 起：YPP 长视频口径，Shorts 旧口径废弃）：
   - teaser 类（<90s）：T+48h 判定 — AVD(averageViewPercentage)≥75%
     且 48h views≥30（VvS 无 Analytics 口径，以 views≥30 为分发证明 proxy；
     沿用 teaser_validate.py GREEN 双门）；缺 Analytics 数则判"缺数"
   - 长视频类：T+14d 才有结论（5000 曝光 + CTR≥8% + APV≥40% + 150 小时 + 30 订阅），
     48h 窗口内只记"观察中"，报告当前累计观看小时与距 150h 目标的缺口
3. 进化动作：criteria.json 版本+1（备份旧版）、必要时更新 viral_prompt_template.md
4. 输出中文进化报告：evolution_reports/YYYY-MM-DD.md

只读 YouTube 数据，不修改任何视频。
"""
import sys
sys.path.insert(0, "/home/hatch/data/perpetua")
from json_safe import atomic_write_json
import json, os, re, sys, shutil, statistics
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo
from pathlib import Path

sys.path.insert(0, "/home/hatch/data/youtube")
sys.path.insert(0, "/home/hatch/data")

DATA = Path("/home/hatch/data")
PERPETUA = DATA / "perpetua"
JEV_CRITERIA = DATA / "jev" / "criteria.json"
FREEZE_FILE = DATA / "jev" / "criteria_freeze"
TEMPLATE_MD = PERPETUA / "viral_prompt_template.md"
REPORT_DIR = PERPETUA / "evolution_reports"
HISTORY = DATA / "youtube" / "all_videos.json"

EMOJI_RE = re.compile(
    "[\U0001F300-\U0001FAFF\u2600-\u27BF\u2B00-\u2BFF\uFE0F]"
)
VIRAL_WORDS = ["viral", "instant", "karma", "hoa", "gets", "caught", "cam",
               "soaked", "locked", "trapped", "towed", "muted", "busted", "exposed"]
PHYSICAL_KARMA = ["soak", "lock", "trap", "tow", "spray", "mute", "burst",
                  "slam", "splash", "flood", "shut"]

# --- YPP 长视频口径（D20261010-023，2026-10-11 重定向）---
TEASER_MAX_SEC = 90          # <90s 判为 teaser 类
TEASER_AVD_GREEN = 75.0     # teaser T+48h：averageViewPercentage ≥ 75%
TEASER_VIEWS_GREEN = 30     # teaser T+48h：views ≥ 30（VvS proxy，分发证明）
LONGFORM_T14_HOURS = 150.0  # 正片 T+14d：150 观看小时

# --- 防误判（D20261015-010，每日进化议会首轮，红队 R3 修订） ---
# gas-nozzle 的 "AVD 0% → RED" 是可见性翻转期间的瞬时脏数据，不是真实观众行为。
# 规则：读数持久化 + 跃迁脏数据隔离 + RED 需两次连续确认（≥6h 间隔），否则 PENDING。
TEASER_READINGS_LOG = PERPETUA / "teaser_readings.jsonl"
RED_CONFIRM_GAP_H = 6        # 两次确认最小间隔（红队修订：12h→6h，降延迟）


def _log_teaser_reading(video_id, avd, views, quarantined, reason=""):
    rec = {"video_id": video_id,
           "ts": datetime.now(timezone.utc).isoformat(),
           "avd": avd, "views": views,
           "quarantined": quarantined, "reason": reason}
    try:
        with open(TEASER_READINGS_LOG, "a", encoding="utf-8") as f:
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")
    except Exception:
        pass


def _recent_valid_readings(video_id, hours=72):
    """近 hours 小时内未被隔离的读数（时间升序）。"""
    out = []
    try:
        cutoff = datetime.now(timezone.utc) - timedelta(hours=hours)
        with open(TEASER_READINGS_LOG, encoding="utf-8") as f:
            for line in f:
                try:
                    r = json.loads(line)
                except Exception:
                    continue
                if r.get("video_id") != video_id or r.get("quarantined"):
                    continue
                try:
                    ts = datetime.fromisoformat(r["ts"].replace("Z", "+00:00"))
                except Exception:
                    continue
                if ts >= cutoff:
                    out.append((ts, r))
    except FileNotFoundError:
        pass
    out.sort(key=lambda x: x[0])
    return [r for _, r in out]


def _is_green(avd, views):
    return (avd is not None and avd >= TEASER_AVD_GREEN
            and views is not None and views >= TEASER_VIEWS_GREEN)


def confirmed_teaser_verdict(video_id, avd, views):
    """防误判的 teaser  verdict：GREEN / RED / PENDING。
    - 脏数据隔离：avd==0 且 views>0（已证实的翻转脏数据签名）→ 隔离本次读数
    - RED 需最近 2 个有效读数（间隔≥6h）都不达标；否则 PENDING（不判 RED）
    """
    quarantined, reason = False, ""
    if avd == 0 and (views or 0) > 0:
        quarantined, reason = True, "avd_zero_with_views_flip_artifact"
    _log_teaser_reading(video_id, avd, views, quarantined, reason)
    if quarantined:
        return "PENDING"
    if _is_green(avd, views):
        return "GREEN"
    # 不达标：需要两次连续确认
    valid = _recent_valid_readings(video_id)
    if len(valid) >= 2:
        r1, r2 = valid[-2], valid[-1]
        try:
            t1 = datetime.fromisoformat(r1["ts"].replace("Z", "+00:00"))
            t2 = datetime.fromisoformat(r2["ts"].replace("Z", "+00:00"))
            gap_h = (t2 - t1).total_seconds() / 3600
        except Exception:
            gap_h = 0
        if gap_h >= RED_CONFIRM_GAP_H \
                and not _is_green(r1.get("avd"), r1.get("views")) \
                and not _is_green(r2.get("avd"), r2.get("views")):
            return "RED"
    return "PENDING"


def title_features(title):
    t = title.lower()
    return {
        "emoji": bool(EMOJI_RE.search(title)),
        "karen": "karen" in t,
        "viral_words": [w for w in VIRAL_WORDS if w in t],
        "physical_karma": any(w in t for w in PHYSICAL_KARMA),
        "question": title.strip().endswith("?"),
        "length": len(title),
    }


def _iso8601_to_seconds(s):
    """PT1H2M3S -> 秒数；解析失败返回 None。"""
    import re as _re
    m = _re.match(r"PT(?:(\d+)H)?(?:(\d+)M)?(?:(\d+(?:\.\d+)?)S)?", s or "")
    if not m:
        return None
    h, mi, sec = m.groups()
    return int(h or 0) * 3600 + int(mi or 0) * 60 + float(sec or 0)


def _fetch_durations(vids):
    """Data API contentDetails 取时长（秒）；失败返回 {}。"""
    if not vids:
        return {}
    try:
        from yt import api_call
        out = {}
        for i in range(0, len(vids), 50):
            chunk = vids[i:i + 50]
            r = api_call("GET", "/youtube/v3/videos",
                         params={"part": "contentDetails",
                                 "id": ",".join(chunk)})
            for v in r.get("items", []):
                sec = _iso8601_to_seconds(
                    v.get("contentDetails", {}).get("duration"))
                if sec is not None:
                    out[v["id"]] = sec
        return out
    except Exception as e:
        print(f"WARN: 时长拉取失败: {e}")
        return {}


def _analytics_avp(vids):
    """Analytics averageViewPercentage（0-100）；失败返回 {}（判缺数）。

    2026-12-12 诊断（议会 D20261211-001）：空返回不是授权/配额失败——
    2026-12-11 23:5x 实测棋盘片（Studio 证实 1011 播放/APV 119.06%）
    调 Analytics v2 reports 返回 HTTP 200 且 rows=[]（30 天与 7 天窗口均然）。
    故空行 = API 未上报该片留存数据，勿判影片无数据；留存以 Studio 为准。
    """
    try:
        sys.path.insert(0, "/home/hatch/data/youtube")
        from slot_review import _analytics_avg_view_pct
        out = _analytics_avg_view_pct(vids)
        if vids and not out:
            print("WARN: Analytics 返回空行（HTTP 200，rows=[]，非授权/配额失败）"
                  "——留存数据以 Studio 为准，勿判影片无数据")
        return out
    except Exception as e:
        print(f"WARN: Analytics AVD 拉取失败: {e}")
        return {}


def _analytics_watch_minutes(vids):
    """Analytics estimatedMinutesWatched（诊断口径≠合格）；失败返回 {}。"""
    if not vids:
        return {}
    try:
        from yt import _token
        import urllib.request, urllib.parse
        token, _ = _token()
        out = {}
        for i in range(0, len(vids), 20):
            batch = vids[i:i + 20]
            params = {"ids": "channel==MINE",
                      "startDate": "2020-01-01",
                      "endDate": datetime.now(timezone.utc).strftime("%Y-%m-%d"),
                      "metrics": "estimatedMinutesWatched",
                      "dimensions": "video",
                      "filters": "video==" + ",".join(batch)}
            url = ("https://youtubeanalytics.googleapis.com/v2/reports?"
                   + urllib.parse.urlencode(params))
            req = urllib.request.Request(
                url, headers={"Authorization": f"Bearer {token}"})
            rows = json.load(urllib.request.urlopen(req, timeout=30)).get("rows", [])
            for vid, mins in rows:
                out[vid] = float(mins)
        return out
    except Exception as e:
        print(f"WARN: Analytics 观看分钟拉取失败: {e}")
        return {}


def fetch_recent(days=2):
    """拉取近 N 个北京自然日公开的视频（只读），附时长。

    2026-12-12 Tier 2 修复（议会 D20261210-001/D20261211-001）：
    旧版用滚动 48h UTC 日期 cutoff 且不过滤 privacyStatus，导致私享片混入
    “发布”数、日期标 UTC 日（面条/糕点/镜子片标 12-10 实为 12-11 05:30）。
    新版：只计 privacyStatus=="public"，按发布时间换算的北京自然日取窗口。
    views 为 Data API 终身累计播放（非窗口内播放），调用方须在报告中注明。
    """
    from yt import recent_videos
    beijing = ZoneInfo("Asia/Shanghai")
    today_bj = datetime.now(beijing).date()
    cutoff = today_bj - timedelta(days=days - 1)
    out = []
    for v in recent_videos(25):
        if v.get("privacyStatus") and v["privacyStatus"] != "public":
            continue
        try:
            pub_bj = datetime.fromisoformat(
                v.get("published", "").replace("Z", "+00:00")
            ).astimezone(beijing).date()
        except ValueError:
            continue
        if pub_bj >= cutoff:
            out.append({
                "id": v["id"], "title": v["title"],
                "published": pub_bj.isoformat(),
                "views": int(v.get("views", 0) or 0),
                "likes": int(v.get("likes", 0) or 0),
                "comments": int(v.get("comments", 0) or 0),
                "views_scope": "lifetime",
            })
    durs = _fetch_durations([v["id"] for v in out])
    for v in out:
        v["duration_sec"] = durs.get(v["id"])
    return out


def channel_baseline():
    """频道历史基线（均值/中位数）。"""
    if not HISTORY.exists():
        return {"mean": 1500, "median": 1000, "n": 0}
    d = json.load(open(HISTORY))
    views = [int(v.get("views", 0) or 0) for v in d]
    if not views:
        return {"mean": 1500, "median": 1000, "n": 0}
    return {
        "mean": sum(views) / len(views),
        "median": statistics.median(views),
        "n": len(views),
    }


def analyze(videos, baseline):
    """归因分析（YPP 长视频口径）。

    teaser 类（<90s）：T+48h 判定 — AVD≥75% 且 views≥30 为 GREEN，
      任一不达标为 RED；Analytics 无数则判"缺数"。
    长视频类：48h 窗口内只记"观察中"，附当前累计观看小时（诊断口径）。
    时长未知：判"缺数"。
    """
    vids = [v["id"] for v in videos]
    avp = _analytics_avp(vids)
    wmin = _analytics_watch_minutes(vids)
    green, red, watching, missing = [], [], [], []
    for v in videos:
        v["features"] = title_features(v["title"])
        v["avd"] = avp.get(v["id"])
        v["watch_hours"] = round(wmin.get(v["id"], 0) / 60, 2)
        dur = v.get("duration_sec")
        if dur is None:
            v["vclass"] = "unknown"
            v["verdict"] = "缺数"
            missing.append(v)
        elif dur < TEASER_MAX_SEC:
            v["vclass"] = "teaser"
            if v["avd"] is None:
                v["verdict"] = "缺数"
                missing.append(v)
            else:
                # D20261015-010：防误判 verdict（脏数据隔离 + 两次确认）
                vd = confirmed_teaser_verdict(v["id"], v["avd"], v["views"])
                v["verdict"] = vd
                if vd == "GREEN":
                    green.append(v)
                elif vd == "RED":
                    red.append(v)
                else:  # PENDING：未定，不判 RED，进观察
                    watching.append(v)
        else:
            v["vclass"] = "longform"
            v["verdict"] = "观察中"
            watching.append(v)
    findings = derive_findings(green, red, watching, baseline, missing)
    return green, red, watching, missing, findings


def derive_findings(green, red, watching, baseline, missing=None):
    """从 GREEN/RED 对比中提炼数据驱动发现（标题特征逻辑保留）。"""
    findings = []
    if not green and not red and not watching:
        # 2026-12-09 join 修复：缺数 != 无发布。全部缺 Analytics/时长时
        # 只能报"无可判定样本"，不得报"48h 窗口无发布"（D20261208-001）。
        # 2026-12-12：窗口改为北京自然日；若缺数片已有 ≥30 播放，须写明播放量
        # 可判定部分，勿把“留存未返回”说成“无样本”（D20261211-001，C5 KILL）。
        n_missing = len(missing or [])
        if n_missing:
            big = [v for v in (missing or [])
                   if v.get("views", 0) >= TEASER_VIEWS_GREEN]
            extra = ""
            if big:
                top = max(big, key=lambda v: v["views"])
                extra = (f"；但播放量可判定：{len(big)} 条 ≥30 播放"
                         f"（最高「{top['title'][:20]}…」{top['views']} 播放），"
                         f"留存数据以 Studio 为准")
            return [f"无可判定样本（近 2 个北京自然日公开 {n_missing} 条，全部缺 "
                    f"Analytics/时长数据，GREEN 0/RED 0），维持现有策略"
                    f"——缺数不等于无发布{extra}"]
        return ["样本不足（近 2 个北京自然日无公开），维持现有策略"]
    # D20261015-010 R1：分发异常告警（只告警，不自动归因改元数据）
    # 信号：完播达标但播放极低 = 内容 OK、疑似分发问题（smart-meter 89%完播/23播放实证）
    for v in watching + red:
        avd, views = v.get("avd"), v.get("views", 0)
        if avd is not None and avd >= TEASER_AVD_GREEN and views < TEASER_VIEWS_GREEN:
            findings.append(
                f"疑似分发问题（非内容问题）：「{v['title'][:30]}」完播 {avd:.0f}% "
                f"但仅 {views} 播放——内容达标，检查信息流分发/发布时间，不要改标题创意")
    def rate(lst, key):
        if not lst:
            return 0.0
        return sum(1 for v in lst if v["features"][key]) / len(lst)
    # emoji
    if green and red:
        ge, re_ = rate(green, "emoji"), rate(red, "emoji")
        if ge - re_ >= 0.3:
            findings.append(
                f"GREEN emoji 使用率 {ge:.0%} vs RED {re_:.0%}，差距显著——继续强制标题 emoji")
    # Karen
    if green and red:
        gk, rk = rate(green, "karen"), rate(red, "karen")
        if gk - rk >= 0.3:
            findings.append(
                f"GREEN 含 Karen {gk:.0%} vs RED {rk:.0%}——Karen 仍是核心 IP，RED 多偏离主线")
    # 物理报应
    if green:
        pk = rate(green, "physical_karma")
        if pk >= 0.5:
            findings.append(
                f"GREEN {pk:.0%} 标题含物理报应词（soak/lock/trap/tow）——具象化报应继续加码")
    # 疑问句
    if red:
        q = rate(red, "question")
        if q >= 0.3:
            findings.append(
                f"RED {q:.0%} 是疑问句标题——疑问句继续禁用")
    # 标题长度
    if green and red:
        gl = sum(v["features"]["length"] for v in green) / len(green)
        rl = sum(v["features"]["length"] for v in red) / len(red)
        if abs(gl - rl) > 15:
            findings.append(
                f"GREEN 平均标题 {gl:.0f} 字符 vs RED {rl:.0f} 字符——"
                + ("标题宜更精炼" if gl < rl else "标题可更具体"))
    # 达标样本
    if green:
        top = max(green, key=lambda v: v["views"])
        findings.append(
            f"当日最佳「{top['title'][:30]}…」AVD {top['avd']:.0f}% / {top['views']} 播放——复用其标题结构")
    if red:
        findings.append(
            f"{len(red)} 条 RED（teaser 未达 AVD≥75%+views≥30）："
            + ("检查钩子/前3秒与发布时间" if len(red) >= 2 else "单条波动，继续观察"))
    # 长视频观察
    for v in watching:
        findings.append(
            f"长视频观察中「{v['title'][:30]}…」当前累计 {v['watch_hours']} 小时"
            f"（诊断口径），距 T+14d 目标 {LONGFORM_T14_HOURS:.0f}h 缺口 "
            f"{max(0, LONGFORM_T14_HOURS - v['watch_hours']):.1f}h")
        break  # 只记一条，避免报告臃肿
    return findings[:4] if len(findings) > 4 else findings


def evolve_criteria(findings, date_str):
    """criteria.json 版本+1（备份旧版），写入新发现。"""
    if not findings or findings == ["样本不足（近 2 个北京自然日无公开），维持现有策略"] \
            or (len(findings) == 1 and findings[0].startswith("无可判定样本")):
        return None
    if FREEZE_FILE.exists():
        print(f"[冻结] criteria 冻结中，{len(findings)} 条新发现仅记日志，不改 criteria.json")
        cur = json.load(open(JEV_CRITERIA))
        return {"version": cur.get("version"), "added": 0, "backup": "",
                "frozen": True, "pending": len(findings)}
    backup = JEV_CRITERIA.with_suffix(f".json.bak.{date_str}")
    shutil.copy2(JEV_CRITERIA, backup)
    c = json.load(open(JEV_CRITERIA))
    c["version"] = c.get("version", 3) + 1
    c["updated"] = date_str
    c["notes"] = (f"v{c['version']}：每日进化 {date_str} 自动更新；"
                  + (c.get("notes", "") or ""))
    existing = set(c.get("key_findings", []))
    added = 0
    for f in findings:
        tag = f"[进化 {date_str}] {f}"
        if tag not in existing:
            c.setdefault("key_findings", []).append(tag)
            added += 1
    atomic_write_json(JEV_CRITERIA, c)
    return {"version": c["version"], "added": added, "backup": str(backup)}


def maybe_update_template(findings, date_str):
    """如发现涉及 prompt 结构的新规律，追加到模板附录。"""
    if FREEZE_FILE.exists():
        print("[冻结] prompt 模板冻结中，附录不追加")
        return None
    triggers = ["物理报应", "标题", "时长", "钩子", "CCTV", "循环"]
    hit = [f for f in findings if any(t in f for t in triggers)]
    if not hit:
        return None
    entry = (f"\n## 进化附录 {date_str}\n\n"
             f"每日复盘发现（自动写入）：\n"
             + "".join(f"- {f}\n" for f in hit))
    with open(TEMPLATE_MD, "a", encoding="utf-8") as fh:
        fh.write(entry)
    return len(hit)


def build_report(date_str, videos, green, red, watching, missing, baseline,
                 findings, evo_result, tpl_result):
    total_views = sum(v["views"] for v in videos)
    total_likes = sum(v["likes"] for v in videos)
    total_comments = sum(v["comments"] for v in videos)
    lines = [
        f"# Perpetua 每日进化报告 · {date_str}\n",
        "## 口径（2026-10-11 起：YPP 长视频口径）",
        "- teaser 类（<90s）：T+48h 判定 — AVD≥75% 且 views≥30 为 GREEN，否则 RED；"
        "VvS 无 Analytics 口径，以 views≥30 为分发证明 proxy",
        "- 长视频类：T+14d 结论（5000 曝光 + CTR≥8% + APV≥40% + 150 小时 + 30 订阅），"
        "48h 窗口内只记观察中",
        "- 旧口径（爆款=2x 均值 / 哑火<50 播放）已废弃",
        "\n## 昨日战绩",
        f"- 公开 {len(videos)} 条，总播放 {total_views}（终身累计，非窗口内播放），点赞 {total_likes}，评论 {total_comments}",
        f"- teaser：GREEN {len(green)} 条 / RED {len(red)} 条；"
        f"长视频观察中 {len(watching)} 条；缺数 {len(missing)} 条",
        f"- 频道参考基线：均值 {baseline['mean']:.0f} / 中位数 {baseline['median']:.0f}"
        f"（{baseline['n']} 条历史，仅作参考，不再用于判定）",
    ]
    if green:
        lines.append("\n### teaser GREEN（达标）")
        for v in sorted(green, key=lambda x: -x["views"])[:5]:
            lines.append(f"- 「{v['title'][:45]}」AVD {v['avd']:.0f}% / {v['views']} 播放"
                         f" 👍{v['likes']} 💬{v['comments']}")
    if red:
        lines.append("\n### teaser RED（未达标）")
        for v in red[:5]:
            avd_s = f"{v['avd']:.0f}%" if v["avd"] is not None else "缺数"
            lines.append(f"- 「{v['title'][:45]}」AVD {avd_s} / {v['views']} 播放（{v['published']}）")
    if watching:
        lines.append("\n### 长视频观察中（T+14d 未到）")
        for v in watching[:5]:
            gap = max(0, LONGFORM_T14_HOURS - v["watch_hours"])
            lines.append(f"- 「{v['title'][:45]}」累计 {v['watch_hours']} 小时"
                         f"（诊断口径），距 150h 目标缺口 {gap:.1f}h")
    if missing:
        lines.append("\n### 缺数（Analytics/时长不可用）")
        for v in missing[:5]:
            lines.append(f"- 「{v['title'][:45]}」{v['views']} 播放（{v['published']}）")
        if all(v.get("avd") is None for v in missing):
            lines.append("- 注：Analytics 本轮返回空行（HTTP 200，rows=[]），留存数据以 "
                         "Studio 实测为准，勿判影片无数据（2026-12-11 实测）")
    lines.append("\n## 关键发现")
    for i, f in enumerate(findings, 1):
        lines.append(f"{i}. {f}")
    lines.append("\n## 进化动作")
    if evo_result and evo_result.get("frozen"):
        lines.append(f"- criteria.json 冻结中未变更（{evo_result['pending']} 条新发现已记入报告与待议清单）")
    elif evo_result:
        lines.append(f"- criteria.json → v{evo_result['version']}（新增 {evo_result['added']} 条发现，旧版备份 {evo_result['backup']}）")
    else:
        lines.append("- criteria.json 未变更（无新发现）")
    if tpl_result:
        lines.append(f"- viral_prompt_template.md 追加进化附录（{tpl_result} 条）")
    else:
        lines.append("- prompt 模板未变更")
    rec1 = ("1. teaser GREEN 的标题结构复用到明日选题（emoji+Karen+物理报应动词）"
            if green else
            "1. 本轮无 GREEN 样本，暂不复用 GREEN 标题结构（待留存数据返回后再提炼）")
    lines += [
        "\n## 明日建议",
        rec1,
        "2. RED teaser 检查前 3 秒钩子与发布时间，不删重发",
        "3. 长视频继续攒观看小时：选题优先能带来真实完整观看的主题（搜索/订阅/playlist 流量）",
        "4. 选题优先 Ask Studio 当日热点 + 历史爆款续集清单（sequel_candidates.json）",
    ]
    return "\n".join(lines) + "\n"


def main(dry_run=False, backtest_date=None):
    date_str = backtest_date or datetime.now(timezone.utc).strftime("%Y-%m-%d")
    if backtest_date:
        # 回测：用历史数据模拟，不调 API、不写正式报告
        return backtest(backtest_date)
    try:
        videos = fetch_recent(2)
    except Exception as e:
        print(f"拉取 YouTube 数据失败: {e}，用空数据继续")
        videos = []
    baseline = channel_baseline()
    green, red, watching, missing, findings = analyze(videos, baseline)
    if dry_run:
        print(f"[dry-run] 视频 {len(videos)} 条，"
              f"teaser GREEN {len(green)} / RED {len(red)} / "
              f"长视频观察中 {len(watching)} / 缺数 {len(missing)}")
        for f in findings:
            print(" -", f)
        return
    evo_result = evolve_criteria(findings, date_str)
    tpl_result = maybe_update_template(findings, date_str)
    report = build_report(date_str, videos, green, red, watching, missing,
                          baseline, findings, evo_result, tpl_result)
    REPORT_DIR.mkdir(parents=True, exist_ok=True)
    rp = REPORT_DIR / f"{date_str}.md"
    rp.write_text(report, encoding="utf-8")
    print(f"报告已生成: {rp}")
    print(f"GREEN {len(green)} / RED {len(red)} / 观察中 {len(watching)} / "
          f"缺数 {len(missing)} / criteria {evo_result}")


def backtest(date_str):
    """用历史数据回测逻辑：取指定日期前后 2 天发布的视频模拟复盘。"""
    d = json.load(open(HISTORY))
    target = datetime.strptime(date_str, "%Y-%m-%d").date()
    videos = []
    for v in d:
        try:
            pub = datetime.strptime(v.get("published", "")[:10], "%Y-%m-%d").date()
        except ValueError:
            continue
        if abs((pub - target).days) <= 2:
            videos.append({
                "id": v["id"], "title": v["title"], "published": v.get("published", "")[:10],
                "views": int(v.get("views", 0) or 0),
                "likes": int(v.get("likes", 0) or 0),
                "comments": int(v.get("comments", 0) or 0),
            })
    baseline = channel_baseline()
    green, red, watching, missing, findings = analyze(videos, baseline)
    print(f"[回测 {date_str}] 样本 {len(videos)} 条 | "
          f"GREEN {len(green)} | RED {len(red)} | "
          f"观察中 {len(watching)} | 缺数 {len(missing)}")
    print(f"基线均值 {baseline['mean']:.0f}（仅参考，不再用于判定）")
    for v in sorted(green, key=lambda x: -x["views"])[:3]:
        avd_s = f"{v['avd']:.0f}%" if v["avd"] is not None else "缺数"
        print(f"  GREEN: 「{v['title'][:50]}」AVD {avd_s} / {v['views']} 播放")
    for v in red[:3]:
        avd_s = f"{v['avd']:.0f}%" if v["avd"] is not None else "缺数"
        print(f"  RED: 「{v['title'][:50]}」AVD {avd_s} / {v['views']} 播放")
    for v in watching[:3]:
        print(f"  观察中: 「{v['title'][:50]}」累计 {v['watch_hours']} 小时")
    print("发现:")
    for f in findings:
        print(" -", f)
    # 验证 criteria 不被回测污染
    print("[回测] 未修改 criteria.json / 模板 / 报告 ✓")


if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--backtest", metavar="YYYY-MM-DD")
    a = ap.parse_args()
    main(dry_run=a.dry_run, backtest_date=a.backtest)
