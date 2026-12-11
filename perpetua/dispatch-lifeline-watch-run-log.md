2026-12-10 08:39 CST DEGRADED exit=1 | dispatcher OK (8740 401) | queue CONFIRMED 认领卡死 claimed=1 最老 2406min | geminigen OK (200 免费档) | arena CONFIRMED 登录/付费墙 | h3 CONFIRMED HTTP 000 | vids SUSPECT | builtin SUSPECT | qc OK | alert=null
2026-12-10 09:49 CST DEGRADED exit=1 | dispatcher OK (8740 401) | queue CONFIRMED 认领卡死 claimed=1 最老 2476min | geminigen OK (200 免费档) | arena CONFIRMED 登录/付费墙 | h3 CONFIRMED HTTP 000 | vids SUSPECT | builtin SUSPECT | qc SUSPECT (2异常，同09:19事件) | alert=null
2026-12-10 12:09 CST DEGRADED exit=1 | dispatcher OK (8740 401) | queue CONFIRMED 认领卡死 claimed=1 最老 2616min | geminigen OK (200 免费档) | arena CONFIRMED 登录/付费墙 | h3 CONFIRMED HTTP 000 | vids SUSPECT | builtin SUSPECT | qc OK (窗口内 2 条，0 异常) | alert=null
2026-12-10 12:59 CST DEGRADED exit=1 | dispatcher OK (8740 401) | queue CONFIRMED 认领卡死 claimed=1 最老 2666min | geminigen OK (200 免费档) | arena CONFIRMED 登录/付费墙 | h3 CONFIRMED HTTP 000 | vids SUSPECT | builtin SUSPECT | qc OK (窗口内 2 条，0 异常) | alert=null
2026-12-10 14:29 CST DEGRADED exit=1 | dispatcher OK (8740 401) | queue CONFIRMED 认领卡死 claimed=1 最老 2756min | geminigen OK (200 免费档) | arena CONFIRMED 登录/付费墙 | h3 CONFIRMED HTTP 000 | vids SUSPECT | builtin SUSPECT | qc OK (窗口内 2 条，0 异常) | alert=null
2026-12-10 15:39 CST DEGRADED exit=1 | dispatcher OK (8740 401) | queue CONFIRMED 认领卡死 claimed=1 最老 2826min | geminigen SUSPECT (探针打不开页面，无法定论会话状态；此前 08:39–14:29 均为 OK 200 免费档) | arena CONFIRMED 登录/付费墙 | h3 CONFIRMED HTTP 000 | vids SUSPECT | builtin SUSPECT | qc OK (窗口内 2 条，0 异常) | alert=null
2026-12-10 16:39 CST DEGRADED exit=1 | dispatcher OK (8740 401) | queue CONFIRMED 认领卡死 claimed=1 最老 2886min | geminigen OK (200 免费档；较15:39 SUSPECT恢复) | arena CONFIRMED 登录/付费墙 | h3 CONFIRMED HTTP 000 | vids SUSPECT | builtin SUSPECT | qc OK | alert=null
2026-12-10 17:09 CST DEGRADED exit=1 | dispatcher OK (8740 401) | queue CONFIRMED 认领卡死 claimed=1 最老 2916min | geminigen OK (200 免费档) | arena CONFIRMED 登录/付费墙 | h3 CONFIRMED HTTP 000 | vids SUSPECT | builtin SUSPECT | qc SUSPECT (窗口内 4 条，2 异常，最新 error probes_failed=1；较 16:39 OK 回落) | alert=null
2026-12-10 18:59 CST DEGRADED exit=1 | dispatcher OK (8740 401) | queue CONFIRMED 认领卡死 claimed=1 最老 3026min | geminigen OK (200 免费档) | arena CONFIRMED 登录/付费墙 | h3 CONFIRMED HTTP 000 | vids SUSPECT | builtin SUSPECT | qc SUSPECT (窗口内 4 条，2 异常，最新 error probes_failed=1；与 17:09 轮相同) | alert=null

## 2026-12-10 19:19 CST (exit=1, DEGRADED, alert=null)
- dispatcher 8740: OK (HTTP 401, expected)
- queue: CONFIRMED — 认领卡死 claimed=1，最老认领 3046 分钟前（>360 分钟），消费者未写回；本地不自动删/改 VPS 认领文件，只升级。同一 1101a 486930 孤儿认领，较 18:49 轮 +30 分钟，无新项。
- geminigen: OK（200 已认证，免费档）
- arena: CONFIRMED — arena.ai/video 被登录/付费墙拦截（不可用，已知）
- h3: CONFIRMED — https://receipt-three-enrollment-friends.trycloudflare.com/mcp 返回 HTTP 000（待验证）
- vids: SUSPECT — 配额恢复日期 2026-11-01 已到，需重新实测
- builtin: SUSPECT — 无 24h 内成功出片记录，状态未知（非已知不可用）
- qc_heartbeat: OK（窗口内 2 条，0 异常）——较 18:49 轮由 SUSPECT 翻回 OK，为本轮唯一状态变化。
- 与 18:49 轮相比：除 qc_heartbeat 翻回 OK 外无状态变化，仅卡死认领时长 +30 分钟。只读探针，未提交任务、未改队列。
2026-12-10 19:29 CST DEGRADED exit=1 | dispatcher OK (8740 401) | queue CONFIRMED 认领卡死 claimed=1 最老 3056min | geminigen OK (200 免费档) | arena CONFIRMED 登录/付费墙 | h3 CONFIRMED HTTP 000 | vids SUSPECT | builtin SUSPECT | qc OK (窗口内 2 条，0 异常) | alert=null
2026-12-10 19:49 CST DEGRADED exit=1 | dispatcher OK (8740 401) | queue CONFIRMED 认领卡死 claimed=1 最老 3076min | geminigen OK (200 免费档) | arena CONFIRMED 登录/付费墙 | h3 CONFIRMED HTTP 000 | vids SUSPECT | builtin SUSPECT | qc OK (窗口内 2 条，0 异常) | alert=null
2026-12-10 21:59 CST DEGRADED exit=1 | dispatcher OK (8740 401) | queue CONFIRMED 认领卡死 claimed=1 最老 3206min | geminigen OK (200 免费档) | arena CONFIRMED 登录/付费墙 | h3 CONFIRMED HTTP 000 | vids SUSPECT | builtin SUSPECT | qc OK (窗口内 2 条，0 异常) | alert=null
2026-12-10 22:29 CST DEGRADED exit=1 | dispatcher OK (8740 401) | queue CONFIRMED 认领卡死 claimed=1 最老 3236min | geminigen OK (200 免费档) | arena CONFIRMED 登录/付费墙 | h3 CONFIRMED HTTP 000 | vids SUSPECT | builtin SUSPECT | qc OK (窗口内 2 条，0 异常) | alert=null
2026-12-11 00:49 CST DEGRADED exit=1 | dispatcher OK (8740 401) | queue CONFIRMED 认领卡死 claimed=1 最老 3376min | geminigen OK (200 免费档) | arena CONFIRMED 登录/付费墙 | h3 CONFIRMED HTTP 000 | vids SUSPECT | builtin SUSPECT | qc OK (窗口内 2 条，0 异常) | alert=null
- 与 00:39 轮相比：无状态变化，仅卡死认领时长 +10 分钟。只读探针，未提交任务、未改队列。
2026-12-11 00:59 CST DEGRADED exit=1 | dispatcher OK (8740 401) | queue CONFIRMED 认领卡死 claimed=1 最老 3386min | geminigen OK (200 免费档) | arena CONFIRMED 登录/付费墙 | h3 CONFIRMED HTTP 000 | vids SUSPECT | builtin SUSPECT | qc SUSPECT (窗口内 4 条，2 异常，最新 error probes_failed=1) | alert=null
- 与 00:49 轮相比：qc_heartbeat 由 OK 回落为 SUSPECT（与 17:09/18:59 轮相同异常），其余无状态变化，仅卡死认领时长 +10 分钟。只读探针，未提交任务、未改队列。
2026-12-11 01:09 CST DEGRADED exit=1 | dispatcher OK (8740 401) | queue CONFIRMED 认领卡死 claimed=1 最老 3396min | geminigen OK (200 免费档) | arena CONFIRMED 登录/付费墙 | h3 CONFIRMED HTTP 000 | vids SUSPECT | builtin SUSPECT | qc SUSPECT (窗口内 4 条，2 异常，最新 error probes_failed=1) | alert=null
- 与 00:59 轮相比：无状态变化，仅卡死认领时长 +10 分钟。只读探针，未提交任务、未改队列。
2026-12-11 01:19 CST DEGRADED exit=1 | dispatcher OK (8740 401) | queue CONFIRMED 认领卡死 claimed=1 最老 3406min | geminigen OK (200 免费档) | arena CONFIRMED 登录/付费墙 | h3 CONFIRMED HTTP 000 | vids SUSPECT | builtin SUSPECT | qc SUSPECT (窗口内 4 条，2 异常，最新 error probes_failed=1) | alert=null
- 与 01:09 轮相比：无状态变化，仅卡死认领时长 +10 分钟。只读探针，未提交任务、未改队列。
2026-12-11 01:39 CST DEGRADED exit=1 | dispatcher OK (8740 401) | queue CONFIRMED 认领卡死 claimed=1 最老 3426min | geminigen SUSPECT (探针打不开页面，无法定论会话状态；较 01:19 轮 OK 回落，此前 15:39 亦曾 SUSPECT 后恢复) | arena CONFIRMED 登录/付费墙 | h3 CONFIRMED HTTP 000 | vids SUSPECT | builtin SUSPECT | qc SUSPECT (窗口内 4 条，2 异常，最新 error probes_failed=1) | alert=null
- 与 01:19 轮相比：geminigen 由 OK 回落为 SUSPECT（探针打不开页面），其余无状态变化，仅卡死认领时长 +20 分钟。只读探针，未提交任务、未改队列。
2026-12-11 01:49 CST DEGRADED exit=1 | dispatcher OK (8740 401) | queue CONFIRMED 认领卡死 claimed=1 最老 3436min | geminigen OK (200 免费档；较 01:39 SUSPECT 恢复) | arena CONFIRMED 登录/付费墙 | h3 CONFIRMED HTTP 000 | vids SUSPECT | builtin SUSPECT | qc OK (窗口内 2 条，0 异常；较 01:39 SUSPECT 恢复) | alert=null
- 与 01:39 轮相比：geminigen 与 qc_heartbeat 双双由 SUSPECT 翻回 OK，其余无状态变化，仅卡死认领时长 +10 分钟。只读探针，未提交任务、未改队列。
2026-12-11 03:09 CST DEGRADED exit=1 | dispatcher OK (8740 401) | queue CONFIRMED 认领卡死 claimed=1 最老 3516min | geminigen SUSPECT (探针打不开页面，无法定论会话状态；较 01:49 OK 回落) | arena CONFIRMED 登录/付费墙 | h3 CONFIRMED HTTP 000 | vids SUSPECT | builtin SUSPECT | qc SUSPECT (窗口内 3 条，2 异常，最新 error probes_failed=1；较 01:49 OK 回落) | alert=持续 DEGRADED 全文
- 与 01:49 轮相比：geminigen 与 qc_heartbeat 双双由 OK 回落为 SUSPECT（均为此前多次出现过的往复波动），其余无状态变化，仅卡死认领时长 +80 分钟。只读探针，未提交任务、未改队列。
--- 2026-12-11 03:29 CST dispatch-lifeline-watch: DEGRADED (exit=1), alert null ---
dispatcher OK (8740/401); queue CONFIRMED stale claim 3536 min (1101a 486930, +10 min vs 03:19, same item); geminigen OK (200, free tier); arena CONFIRMED login-wall blocked; H3 CONFIRMED HTTP 000; vids SUSPECT; builtin SUSPECT; qc_heartbeat SUSPECT (window 4 items, probes_failed=1 collect probe anomaly — unchanged vs 03:19, flapping OK/SUSPECT across the night). No status change vs 03:19 except claim aging. No new fault type. Read-only probe, no task submitted, queue untouched.
--- 2026-12-11 03:49 CST dispatch-lifeline-watch: DEGRADED (exit=1), alert null ---
dispatcher OK (8740/401); queue CONFIRMED stale claim 3556 min (1101a 486930, +30 min vs 03:19, same item); geminigen OK (200, free tier); arena CONFIRMED login-wall blocked; H3 CONFIRMED HTTP 000; vids SUSPECT; builtin SUSPECT; qc_heartbeat OK (was SUSPECT at 03:19 with probes_failed=1 — recovered this run). No new fault type. Read-only probe, no task submitted, queue untouched.

--- 2026-12-11 03:59 CST dispatch-lifeline-watch: DEGRADED (exit=1), alert null ---
dispatcher OK (8740/401); queue CONFIRMED stale claim 3566 min (1101a 486930, +10 min vs 03:49, same item); geminigen SUSPECT (probe page failed to open, session state undetermined — flipped back from OK at 03:49, flapping OK/SUSPECT across the night); arena CONFIRMED login-wall blocked; H3 CONFIRMED HTTP 000; vids SUSPECT; builtin SUSPECT; qc_heartbeat OK (window 2 items, 0 anomalies — unchanged vs 03:49). Status change vs 03:49: geminigen OK→SUSPECT only. No new fault type. Read-only probe, no task submitted, queue untouched.

--- 2026-12-11 04:09 CST dispatch-lifeline-watch: DEGRADED (exit=1), alert null ---
dispatcher OK (8740/401); queue CONFIRMED stale claim 3576 min (1101a 486930, +10 min vs 03:59, same item); geminigen SUSPECT (probe page failed to open, session state undetermined — unchanged vs 03:59); arena CONFIRMED login-wall blocked; H3 CONFIRMED HTTP 000; vids SUSPECT; builtin SUSPECT; qc_heartbeat OK (window 2 items, 0 anomalies — unchanged vs 03:59). Status change vs 03:59: none (queue age +10 min only). No new fault type. Read-only probe, no task submitted, queue untouched.
2026-12-11 06:19 CST DEGRADED exit=1 | dispatcher OK (8740 401) | queue CONFIRMED 认领卡死 claimed=1 最老 3706min | geminigen OK (200 免费档；较 04:09 SUSPECT 恢复) | arena CONFIRMED 登录/付费墙 | h3 CONFIRMED HTTP 000 | vids SUSPECT | builtin SUSPECT | qc OK (窗口内 2 条，0 异常) | alert=持续 DEGRADED 全文
- 与 04:09 轮相比：geminigen 由 SUSPECT 翻回 OK，其余无状态变化，仅卡死认领时长 +130 分钟。只读探针，未提交任务、未改队列。
2026-12-11 06:49 CST DEGRADED exit=1 | dispatcher OK (8740 401) | queue CONFIRMED 认领卡死 claimed=1 最老 3736min | geminigen OK (200 免费档) | arena CONFIRMED 登录/付费墙 | h3 CONFIRMED HTTP 000 | vids SUSPECT | builtin SUSPECT | qc OK (窗口内 2 条，0 异常) | alert=null
- 与 06:19 轮相比：无状态变化，仅卡死认领时长 +30 分钟（同一 1101a 486930 孤儿认领）。只读探针，未提交任务、未改队列。
2026-12-11 07:29 CST DEGRADED exit=1 | dispatcher OK (8740 401) | queue CONFIRMED 认领卡死 claimed=1 最老 3776min | geminigen SUSPECT (探针打不开页面，无法定论会话状态；较 06:49 OK 翻回) | arena CONFIRMED 登录/付费墙 | h3 CONFIRMED HTTP 000 | vids SUSPECT | builtin SUSPECT | qc_heartbeat SUSPECT (窗口内 4 条，最新 error：probes_failed=1 collect 轮次探针异常；较 06:49 OK 翻回) | alert=null
- 与 06:49 轮相比：geminigen 由 OK 翻回 SUSPECT，qc_heartbeat 由 OK 翻回 SUSPECT（新增探针异常），其余无状态变化，仅卡死认领时长 +40 分钟（同一 1101a 486930 孤儿认领，累计 3776 分钟≈62.9 小时）。只读探针，未提交任务、未改队列。
2026-12-11 08:29 CST DEGRADED exit=1 | dispatcher OK (8740 401) | queue CONFIRMED 认领卡死 claimed=1 最老 3836min | geminigen OK (200 免费档；较 07:29 SUSPECT 恢复) | arena CONFIRMED 登录/付费墙 | h3 CONFIRMED HTTP 000 | vids SUSPECT | builtin SUSPECT | qc OK (窗口内 2 条，0 异常；较 07:29 SUSPECT 恢复) | alert=null
- 与 07:29 轮相比：geminigen 与 qc_heartbeat 双双由 SUSPECT 翻回 OK（夜间多次往复波动），其余无状态变化，仅卡死认领时长 +60 分钟（同一 1101a 孤儿认领，累计 3836 分钟≈63.9 小时）。只读探针，未提交任务、未改队列。
2026-12-11 08:49 CST DEGRADED exit=1 | dispatcher OK (8740 401) | queue CONFIRMED 认领卡死 claimed=1 最老 3856min | geminigen SUSPECT (探针打不开页面，无法定论会话状态；较 08:39 OK 翻回) | arena CONFIRMED 登录/付费墙 | h3 CONFIRMED HTTP 000 | vids SUSPECT | builtin SUSPECT | qc OK (窗口内 2 条，0 异常) | alert=null
- 与 08:39 轮相比：仅 geminigen 由 OK 翻回 SUSPECT（夜间多次往复波动，探针不稳定、未证实会话掉线），其余无状态变化，仅卡死认领时长 +10 分钟（同一 1101a 486930 孤儿认领，累计 3856 分钟≈64.3 小时）。只读探针，未提交任务、未改队列。
2026-12-11 09:09 CST DEGRADED exit=1 | dispatcher OK (8740 401) | queue CONFIRMED 认领卡死 claimed=1 最老 3876min | geminigen OK (200 免费档；较 08:49 SUSPECT 恢复) | arena CONFIRMED 登录/付费墙 | h3 CONFIRMED HTTP 000 | vids SUSPECT | builtin SUSPECT | qc OK (窗口内 2 条，0 异常) | alert=null
- 与 08:49 轮相比：仅 geminigen 由 SUSPECT 翻回 OK（夜间多次往复波动，探针不稳定、未证实会话掉线），其余无状态变化，仅卡死认领时长 +20 分钟（同一 1101a 486930 孤儿认领，累计 3876 分钟≈64.6 小时）。只读探针，未提交任务、未改队列。
2026-12-11 09:20 CST DEGRADED exit=1 | dispatcher OK (8740 401) | queue CONFIRMED 认领卡死 claimed=1 最老 3886min | geminigen OK (200 免费档) | arena CONFIRMED 登录/付费墙 | h3 CONFIRMED HTTP 000 | vids SUSPECT | builtin SUSPECT | qc_heartbeat SUSPECT (窗口内 4 条，最新 error：probes_failed=1 collect 轮次探针异常；较 09:09 OK 翻回) | alert=null
- 与 09:09 轮相比：仅 qc_heartbeat 由 OK 翻回 SUSPECT（与 07:29 同一探针异常，夜间多次往复波动），其余无状态变化，仅卡死认领时长 +10 分钟（同一 1101a 486930 孤儿认领，累计 3886 分钟≈64.8 小时）。只读探针，未提交任务、未改队列。

## 2026-12-11 09:30 CST (run 09:29:16, exit=1 DEGRADED)
- dispatcher 8740: OK (HTTP 401, alive)
- queue: CONFIRMED — 认领卡死 claimed=1，最老认领 3896 分钟前（>360 分钟），消费者未写回（本地不自动删/改 VPS 认领文件，只升级）
- geminigen: OK (200 已认证，免费档）
- arena: CONFIRMED — arena.ai/video 被登录/付费墙拦截（不可用）
- h3: CONFIRMED — https://receipt-three-enrollment-friends.trycloudflare.com/mcp 返回 HTTP 000（待验证）
- vids: SUSPECT — 配额恢复日期 2026-11-01 已到，需重新实测
- builtin: SUSPECT — 无 24h 内成功出片记录，状态未知（非已知不可用）
- qc_heartbeat: SUSPECT — qc 探针异常 2 项（窗口内 4 条，最新 error：probes_failed=1 collect 轮次探针异常）
- alert: null
2026-12-11 09:40 CST DEGRADED exit=1 | dispatcher OK (8740 401) | queue CONFIRMED 认领卡死 claimed=1 最老 3906min | geminigen SUSPECT (探针打不开页面，无法定论会话状态；较 09:30 OK 翻回) | arena CONFIRMED 登录/付费墙 | h3 CONFIRMED HTTP 000 | vids SUSPECT | builtin SUSPECT | qc_heartbeat SUSPECT (窗口内 4 条，最新 error：probes_failed=1 collect 轮次探针异常) | alert=null
- 与 09:30 轮相比：仅 geminigen 由 OK 翻回 SUSPECT（夜间多次往复波动，探针不稳定、未证实会话掉线），其余无状态变化，仅卡死认领时长 +10 分钟（同一 1101a 486930 孤儿认领，累计 3906 分钟≈65.1 小时）。只读探针，未提交任务、未改队列。
2026-12-11 10:00 CST DEGRADED exit=1 | dispatcher OK (8740 401) | queue CONFIRMED 认领卡死 claimed=1 最老 3926min | geminigen SUSPECT (探针打不开页面，无法定论会话状态；较 09:49 无变化) | arena CONFIRMED 登录/付费墙 | h3 CONFIRMED HTTP 000 | vids SUSPECT | builtin SUSPECT | qc OK (窗口内 2 条，0 异常；较 09:49 SUSPECT 恢复) | alert=null
- 与 09:49 轮相比：仅 qc_heartbeat 由 SUSPECT 翻回 OK，其余无状态变化，仅卡死认领时长 +10 分钟（同一 1101a 486930 孤儿认领，累计 3926 分钟≈65.4 小时）。只读探针，未提交任务、未改队列。
2026-12-11 10:30 CST DEGRADED exit=1 | dispatcher OK (8740 401) | queue CONFIRMED 认领卡死 claimed=1 最老 3956min | geminigen OK (200 免费档；较 10:00 SUSPECT 恢复) | arena CONFIRMED 登录/付费墙 | h3 CONFIRMED HTTP 000 | vids SUSPECT | builtin SUSPECT | qc OK (窗口内 2 条，0 异常) | alert=null
- 与 10:00 轮相比：仅 geminigen 由 SUSPECT 翻回 OK（夜间多次往复波动，探针不稳定、未证实会话掉线），其余无状态变化，仅卡死认领时长 +30 分钟（同一 1101a 486930 孤儿认领，累计 3956 分钟≈65.9 小时）。只读探针，未提交任务、未改队列。

## 2026-12-11 10:39 CST — DEGRADED (exit=1, alert=null)
- dispatcher 8740 OK (HTTP 401, expected)
- mcp-b queue: 孤儿认领 1101a 486930 卡死 3,966 分钟（≈66.1h，10:10 轮 3,936 分钟，仍在老化）；本地不自动删/改 VPS 认领文件，只升级
- geminigen OK（200 已认证，免费档）——10:10 轮恢复后保持 OK
- arena.ai/video 被登录/付费墙拦截（不可用，CONFIRMED，无变化）
- H3 https://receipt-three-enrollment-friends.trycloudflare.com/mcp 返回 HTTP 000（CONFIRMED，无变化）
- vids 配额 SUSPECT（恢复日期 2026-11-01 已到，需重新实测）
- builtin SUSPECT（无 24h 内成功出片记录，状态未知）
- qc_heartbeat OK（窗口内 2 条，0 异常）
- 只读探针，未提交任务、未改队列
2026-12-11 10:50 CST DEGRADED exit=1 | dispatcher OK (8740 401) | queue CONFIRMED 认领卡死 claimed=1 最老 3976min | geminigen OK (200 免费档) | arena CONFIRMED 登录/付费墙 | h3 CONFIRMED HTTP 000 | vids SUSPECT | builtin SUSPECT | qc OK (窗口内 2 条，0 异常) | alert=null
- 与 10:39 轮相比：无状态变化，仅卡死认领时长 +10 分钟（同一 1101a 486930 孤儿认领，累计 3976 分钟≈66.3 小时）。只读探针，未提交任务、未改队列。
2026-12-11 11:00 CST DEGRADED exit=1 | dispatcher OK (8740 401) | queue CONFIRMED 认领卡死 claimed=1 最老 3986min | geminigen SUSPECT (探针打不开页面，无法定论会话状态；较 10:50 OK 翻回) | arena CONFIRMED 登录/付费墙 | h3 CONFIRMED HTTP 000 | vids SUSPECT | builtin SUSPECT | qc OK (窗口内 2 条，0 异常) | alert=非空（持续 DEGRADED 全文告警）
- 与 10:50 轮相比：仅 geminigen 由 OK 翻回 SUSPECT（夜间多次往复波动，探针不稳定、未证实会话掉线），其余无状态变化，仅卡死认领时长 +10 分钟（同一 1101a 486930 孤儿认领，累计 3986 分钟≈66.4 小时）。只读探针，未提交任务、未改队列。
2026-12-11 11:40 CST DEGRADED exit=1 | dispatcher OK (8740 401) | queue CONFIRMED 认领卡死 claimed=1 最老 4026min | geminigen SUSPECT (探针打不开页面，无法定论会话状态；较 11:00 无变化) | arena CONFIRMED 登录/付费墙 | h3 CONFIRMED HTTP 000 | vids SUSPECT | builtin SUSPECT | qc_heartbeat SUSPECT (窗口内 4 条，最新 error：probes_failed=1 collect 轮次探针异常；较 11:00 OK 翻回) | alert=null
- 与 11:00 轮相比：仅 qc_heartbeat 由 OK 翻回 SUSPECT（09:19/09:40 轮亦为同款 SUSPECT，属往复波动），其余无状态变化，仅卡死认领时长 +40 分钟（同一 1101a 486930 孤儿认领，累计 4026 分钟≈67.1 小时）。只读探针，未提交任务、未改队列。
2026-12-11 12:50 CST DEGRADED exit=1 | dispatcher OK (8740 401) | queue CONFIRMED 认领卡死 claimed=1 最老 4096min | geminigen SUSPECT (探针打不开页面，无法定论会话状态；较 11:40 无变化) | arena CONFIRMED 登录/付费墙 | h3 CONFIRMED HTTP 000 | vids SUSPECT | builtin SUSPECT | qc OK (窗口内 2 条，0 异常；较 11:40 SUSPECT 恢复) | alert=null
- 与 11:40 轮相比：仅 qc_heartbeat 由 SUSPECT 翻回 OK（09:20/09:40/11:40 同款波动，属往复），其余无状态变化，仅卡死认领时长 +70 分钟（同一 1101a 486930 孤儿认领，累计 4096 分钟≈68.3 小时）。只读探针，未提交任务、未改队列。
2026-12-11 13:00 CST DEGRADED exit=1 | dispatcher OK (8740 401) | queue CONFIRMED 认领卡死 claimed=1 最老 4106min | geminigen SUSPECT (探针打不开页面，无法定论会话状态；较 12:50 无变化) | arena CONFIRMED 登录/付费墙 | h3 CONFIRMED HTTP 000 | vids SUSPECT | builtin SUSPECT | qc OK (窗口内 2 条，0 异常；较 12:50 无变化) | alert=null
- 与 12:50 轮相比：无状态变化，仅卡死认领时长 +10 分钟（同一 1101a 486930 孤儿认领，累计 4106 分钟≈68.4 小时）。只读探针，未提交任务、未改队列。
2026-12-11 13:29 CST DEGRADED exit=1 | dispatcher OK (8740 401) | queue CONFIRMED 认领卡死 claimed=1 最老 4136min | geminigen OK (200 已认证，免费档) | arena CONFIRMED 登录/付费墙 | h3 CONFIRMED HTTP 000 | vids SUSPECT | builtin SUSPECT | qc SUSPECT (窗口内 4 条，最新 error: probes_failed=1 collect 轮次探针异常) | alert=null
- 与 13:00 轮相比：geminigen 由 SUSPECT 翻回 OK（会话活，200 已认证）；qc_heartbeat 由 OK 翻回 SUSPECT（往复波动）；其余无状态变化，仅卡死认领时长 +30 分钟（同一 1101a 486930 孤儿认领，累计 4136 分钟≈68.9 小时）。只读探针，未提交任务、未改队列。
2026-12-11 14:20 CST DEGRADED exit=1 | dispatcher OK (8740 401) | queue CONFIRMED 认领卡死 claimed=1 最老 4186min | geminigen OK (200 免费档) | arena CONFIRMED 登录/付费墙 | h3 CONFIRMED HTTP 000 | vids SUSPECT | builtin SUSPECT | qc OK (窗口内 2 条，0 异常；较 13:29 SUSPECT 恢复) | alert=null
- 与 13:29 轮相比：仅 qc_heartbeat 由 SUSPECT 翻回 OK（往复波动）；其余无状态变化，仅卡死认领时长 +50 分钟（同一 1101a 486930 孤儿认领，累计 4186 分钟≈69.8 小时）。只读探针，未提交任务、未改队列。
2026-12-11 15:29 CST DEGRADED exit=1 | dispatcher OK (8740 401) | queue CONFIRMED 认领卡死 claimed=1 最老 4256min | geminigen SUSPECT (探针打不开页面，无法定论会话状态；较 14:20 OK 翻回，15:19 轮亦为 SUSPECT) | arena CONFIRMED 登录/付费墙 | h3 CONFIRMED HTTP 000 | vids SUSPECT | builtin SUSPECT | qc_heartbeat SUSPECT (窗口内 4 条，最新 error：probes_failed=1 collect 轮次探针异常；较 14:20 OK 翻回，15:19 轮亦为 SUSPECT) | alert=null
- 与 15:19 轮相比：无状态变化，仅卡死认领时长 +10 分钟（同一 1101a 486930 孤儿认领，累计 4256 分钟≈70.9 小时）。只读探针，未提交任务、未改队列。
2026-12-11 15:49 CST DEGRADED exit=1 | dispatcher OK (8740 401) | queue CONFIRMED 认领卡死 claimed=1 最老 4276min | geminigen SUSPECT (探针打不开页面，无法定论会话状态；较 15:29 无变化) | arena CONFIRMED 登录/付费墙 | h3 CONFIRMED HTTP 000 | vids SUSPECT | builtin SUSPECT | qc_heartbeat SUSPECT (窗口内 4 条，最新 error：probes_failed=1 collect 轮次探针异常；较 15:29 无变化) | alert=非空（持续 DEGRADED 全文告警）
- 与 15:29 轮相比：无状态变化，仅卡死认领时长 +20 分钟（同一 1101a 486930 孤儿认领，累计 4276 分钟≈71.3 小时）。只读探针，未提交任务、未改队列。
2026-12-11 17:29 CST DEGRADED exit=1 | dispatcher OK (8740 401) | queue CONFIRMED 认领卡死 claimed=1 最老 4376min | geminigen OK (200 已认证，免费档；较 17:19 SUSPECT 翻回) | arena CONFIRMED 登录/付费墙 | h3 CONFIRMED HTTP 000 | vids SUSPECT | builtin SUSPECT | qc_heartbeat SUSPECT (窗口内 4 条，最新 error：probes_failed=1 collect 轮次探针异常；较 17:19 无变化) | alert=非空（持续 DEGRADED 全文告警）
- 与 17:19 轮相比：仅 geminigen 由 SUSPECT 翻回 OK；其余无状态变化，仅卡死认领时长 +10 分钟（同一 1101a 486930 孤儿认领，累计 4376 分钟≈72.9 小时）。只读探针，未提交任务、未改队列。
- 2026-12-11 18:19 CST DEGRADED (exit=1): dispatcher OK (8740 HTTP 401); queue CONFIRMED 认领卡死 claimed=1, 最老认领 4426 分钟前 (>360), 消费者未写回 (与 18:09 轮同一卡死认领, 老化约 10 分钟); geminigen SUSPECT 探针打不开页面无法定论; arena SUSPECT 探针执行失败无法定论 (18:09 轮为 CONFIRMED 登录/付费墙拦截, 本轮探针未跑出结论, 非状态好转); H3 CONFIRMED trycloudflare 地址 HTTP 000 待验证; vids SUSPECT 配额恢复日 2026-11-01 已到需重测; builtin SUSPECT 无 24h 内成功出片记录; qc 心跳 OK (2 条, 0 异常); alert=null.
2026-12-11 18:49 CST DEGRADED exit=1 | dispatcher OK (8740 401) | queue CONFIRMED 认领卡死 claimed=1 最老 4456min | geminigen SUSPECT (探针打不开页面，无法定论会话状态；较 18:19 无变化) | arena CONFIRMED 登录/付费墙 (较 18:19 SUSPECT 探针失败翻回，探针恢复结论、非可用性好转) | h3 CONFIRMED HTTP 000 | vids SUSPECT | builtin SUSPECT | qc OK (窗口内 2 条，0 异常) | alert=null
- 与 18:19 轮相比：仅 arena 由 SUSPECT 翻回 CONFIRMED（探针重新跑出拦截结论）；其余无状态变化，仅卡死认领时长 +30 分钟（同一 1101a 486930 孤儿认领，累计 4456 分钟≈74.3 小时）。只读探针，未提交任务、未改队列。

## 2026-12-11 19:39 CST — DEGRADED (exit=1)
- dispatcher 8740: OK (HTTP 401)
- queue: CONFIRMED — 认领卡死 claimed=1，最老认领 4506 分钟前（>360 分钟），消费者未写回
- geminigen: SUSPECT — 探针打不开页面，无法定论会话状态
- arena: CONFIRMED — arena.ai/video 被登录/付费墙拦截（不可用）
- H3: CONFIRMED — https://receipt-three-enrollment-friends.trycloudflare.com/mcp 返回 HTTP 000（待验证）
- vids: SUSPECT — 配额恢复日期 2026-11-01 已到，需重新实测
- builtin: SUSPECT — 无 24h 内成功出片记录，状态未知
- qc_heartbeat: SUSPECT — 探针异常 2 项（窗口内 4 条，最新 error：probes_failed=1 collect 轮次探针异常）
- alert: null
2026-12-11 21:49 CST DEGRADED exit=1 | dispatcher OK (8740 401) | queue CONFIRMED 认领卡死 claimed=1 最老 4636min | geminigen SUSPECT (探针打不开页面，无法定论会话状态；较 19:39 无变化) | arena CONFIRMED 登录/付费墙 | h3 CONFIRMED HTTP 000 | vids SUSPECT | builtin SUSPECT | qc_heartbeat SUSPECT (窗口内 4 条，最新 error：probes_failed=1 collect 轮次探针异常；较 19:39 无变化) | alert=null
- 与 19:39 轮相比：无状态变化，仅卡死认领时长 +130 分钟（同一 1101a 486930 孤儿认领，累计 4636 分钟≈77.3 小时）。只读探针，未提交任务、未改队列。

## 2026-12-11 22:09 CST — DEGRADED (exit=1)
- dispatcher 8740: OK (HTTP 401)
- queue: CONFIRMED — 认领卡死 claimed=1，最老认领 4656 分钟前（>360 分钟），消费者未写回
- geminigen: OK — 会话活（200 已认证，免费档）
- arena: CONFIRMED — arena.ai/video 被登录/付费墙拦截（不可用）
- H3: CONFIRMED — https://receipt-three-enrollment-friends.trycloudflare.com/mcp 返回 HTTP 000（待验证）
- vids: SUSPECT — 配额恢复日期 2026-11-01 已到，需重新实测
- builtin: SUSPECT — 无 24h 内成功出片记录，状态未知
- qc_heartbeat: OK — 心跳正常（窗口内 2 条，0 异常）
- alert: null
2026-12-11 22:09 CST DEGRADED exit=1 | dispatcher OK (8740 401) | queue CONFIRMED 认领卡死 claimed=1 最老 4656min | geminigen OK (会话活 200 已认证；较 21:49 SUSPECT 探针打不开页面好转，探针恢复结论) | arena CONFIRMED 登录/付费墙 | h3 CONFIRMED HTTP 000 | vids SUSPECT | builtin SUSPECT | qc_heartbeat OK (窗口内 2 条，0 异常；较 21:49 SUSPECT 翻回 OK) | alert=null
- 与 21:49 轮相比：geminigen 与 qc_heartbeat 均由 SUSPECT 翻回 OK（探针重新跑出正常结论，非可用性突变）；其余无状态变化，仅卡死认领时长 +20 分钟（同一 1101a 486930 孤儿认领，累计 4656 分钟≈77.6 小时）。只读探针，未提交任务、未改队列。

## 2026-12-11 22:29 CST — DEGRADED (exit=1)
- dispatcher 8740: OK (HTTP 401)
- queue: CONFIRMED — 认领卡死 claimed=1，最老认领 4676 分钟前（>360 分钟），消费者未写回
- geminigen: SUSPECT — 探针打不开页面，无法定论会话状态
- arena: CONFIRMED — arena.ai/video 被登录/付费墙拦截（不可用）
- H3: CONFIRMED — https://receipt-three-enrollment-friends.trycloudflare.com/mcp 返回 HTTP 000（待验证）
- vids: SUSPECT — 配额恢复日期 2026-11-01 已到，需重新实测
- builtin: SUSPECT — 无 24h 内成功出片记录，状态未知
- qc_heartbeat: OK — 心跳正常（窗口内 2 条，0 异常）
- alert: null
2026-12-11 22:29 CST DEGRADED exit=1 | dispatcher OK (8740 401) | queue CONFIRMED 认领卡死 claimed=1 最老 4676min | geminigen SUSPECT (探针打不开页面，无法定论会话状态；较 22:19 OK 翻回，今日第 4 次往复) | arena CONFIRMED 登录/付费墙 | h3 CONFIRMED HTTP 000 | vids SUSPECT | builtin SUSPECT | qc_heartbeat OK (窗口内 2 条，0 异常) | alert=null
- 与 22:19 轮相比：仅 geminigen 由 OK 翻回 SUSPECT（探针打不开页面，往复波动，非确认掉线）；其余无状态变化，仅卡死认领时长 +10 分钟（同一 1101a 486930 孤儿认领，累计 4676 分钟≈77.9 小时）。只读探针，未提交任务、未改队列。

## 2026-12-11 23:09 CST — DEGRADED (exit=1)
- dispatcher 8740: OK (HTTP 401)
- queue: CONFIRMED — 认领卡死 claimed=1，最老认领 4716 分钟前（>360 分钟），消费者未写回
- geminigen: SUSPECT — 探针打不开页面，无法定论会话状态
- arena: CONFIRMED — arena.ai/video 被登录/付费墙拦截（不可用）
- H3: CONFIRMED — https://receipt-three-enrollment-friends.trycloudflare.com/mcp 返回 HTTP 000（待验证）
- vids: SUSPECT — 配额恢复日期 2026-11-01 已到，需重新实测
- builtin: SUSPECT — 无 24h 内成功出片记录，状态未知
- qc_heartbeat: OK — 心跳正常（窗口内 2 条，0 异常）
- alert: null
2026-12-11 23:09 CST DEGRADED exit=1 | dispatcher OK (8740 401) | queue CONFIRMED 认领卡死 claimed=1 最老 4716min | geminigen SUSPECT (探针打不开页面，无法定论会话状态；较 22:29 无变化) | arena CONFIRMED 登录/付费墙 | h3 CONFIRMED HTTP 000 | vids SUSPECT | builtin SUSPECT | qc_heartbeat OK (窗口内 2 条，0 异常) | alert=null
- 与 22:29 轮相比：无状态变化，仅卡死认领时长 +40 分钟（同一 1101a 486930 孤儿认领，累计 4716 分钟≈78.6 小时）。只读探针，未提交任务、未改队列。

## 2026-12-11 23:29 CST — DEGRADED (exit=1)
- dispatcher 8740: OK (HTTP 401)
- queue: CONFIRMED — 认领卡死 claimed=1，最老认领 4736 分钟前（>360 分钟），消费者未写回
- geminigen: SUSPECT — 探针打不开页面，无法定论会话状态
- arena: CONFIRMED — arena.ai/video 被登录/付费墙拦截（不可用）
- H3: CONFIRMED — https://receipt-three-enrollment-friends.trycloudflare.com/mcp 返回 HTTP 000（待验证）
- vids: SUSPECT — 配额恢复日期 2026-11-01 已到，需重新实测
- builtin: SUSPECT — 无 24h 内成功出片记录，状态未知
- qc_heartbeat: SUSPECT — 探针异常 2 项（窗口内 4 条，最新 error：probes_failed=1 collect 轮次探针异常）
- alert: null
2026-12-11 23:29 CST DEGRADED exit=1 | dispatcher OK (8740 401) | queue CONFIRMED 认领卡死 claimed=1 最老 4736min | geminigen SUSPECT (探针打不开页面，无法定论会话状态；较 23:09 无变化) | arena CONFIRMED 登录/付费墙 | h3 CONFIRMED HTTP 000 | vids SUSPECT | builtin SUSPECT | qc_heartbeat SUSPECT (窗口内 4 条，探针异常 2 项；较 23:09 OK 翻回 SUSPECT) | alert=null
- 与 23:09 轮相比：qc_heartbeat 由 OK 翻回 SUSPECT（collect 轮次探针异常 probes_failed=1，窗口内 4 条、异常 2 项）；其余无状态变化，仅卡死认领时长 +20 分钟（同一 1101a 486930 孤儿认领，累计 4736 分钟≈78.9 小时）。只读探针，未提交任务、未改队列。

## 2026-12-11 23:39 CST — DEGRADED (exit=1)
- dispatcher 8740: OK (HTTP 401)
- queue: CONFIRMED — 认领卡死 claimed=1，最老认领 4746 分钟前（>360 分钟），消费者未写回
- geminigen: SUSPECT — 探针打不开页面，无法定论会话状态
- arena: CONFIRMED — arena.ai/video 被登录/付费墙拦截（不可用）
- H3: CONFIRMED — https://receipt-three-enrollment-friends.trycloudflare.com/mcp 返回 HTTP 000（待验证）
- vids: SUSPECT — 配额恢复日期 2026-11-01 已到，需重新实测
- builtin: SUSPECT — 无 24h 内成功出片记录，状态未知
- qc_heartbeat: SUSPECT — 探针异常 2 项（窗口内 4 条，最新 error：probes_failed=1 collect 轮次探针异常）
- alert: 非空 — "分发器生命线状态：持续 DEGRADED"
2026-12-11 23:39 CST DEGRADED exit=1 | dispatcher OK (8740 401) | queue CONFIRMED 认领卡死 claimed=1 最老 4746min | geminigen SUSPECT (探针打不开页面，无法定论会话状态；较 23:29 无变化) | arena CONFIRMED 登录/付费墙 | h3 CONFIRMED HTTP 000 | vids SUSPECT | builtin SUSPECT | qc_heartbeat SUSPECT (窗口内 4 条，探针异常 2 项；较 23:29 无变化) | alert=非空（持续 DEGRADED）
- 与 23:29 轮相比：无状态变化，仅卡死认领时长 +10 分钟（同一 1101a 486930 孤儿认领，累计 4746 分钟≈79.1 小时）。只读探针，未提交任务、未改队列。

## 2026-12-12 00:00 CST — DEGRADED (exit=1)
- dispatcher 8740: OK (HTTP 401)
- queue: CONFIRMED — 认领卡死 claimed=1，最老认领 4766 分钟前（>360 分钟），消费者未写回
- geminigen: SUSPECT — 探针打不开页面，无法定论会话状态
- arena: CONFIRMED — arena.ai/video 被登录/付费墙拦截（不可用）
- H3: CONFIRMED — https://receipt-three-enrollment-friends.trycloudflare.com/mcp 返回 HTTP 000（待验证）
- vids: SUSPECT — 配额恢复日期 2026-11-01 已到，需重新实测
- builtin: SUSPECT — 无 24h 内成功出片记录，状态未知
- qc_heartbeat: OK — 心跳正常（窗口内 2 条，0 异常）
- alert: null
2026-12-12 00:00 CST DEGRADED exit=1 | dispatcher OK (8740 401) | queue CONFIRMED 认领卡死 claimed=1 最老 4766min | geminigen SUSPECT (探针打不开页面，无法定论会话状态；较 23:39 无变化) | arena CONFIRMED 登录/付费墙 | h3 CONFIRMED HTTP 000 | vids SUSPECT | builtin SUSPECT | qc_heartbeat OK (窗口内 2 条 0 异常；较 23:39 SUSPECT 翻回 OK) | alert=null
- 与 23:39 轮相比：qc_heartbeat 由 SUSPECT 翻回 OK（collect 轮次探针异常消除）；其余无状态变化，仅卡死认领时长 +20 分钟（同一 1101a 486930 孤儿认领，累计 4766 分钟≈79.4 小时）。只读探针，未提交任务、未改队列。
