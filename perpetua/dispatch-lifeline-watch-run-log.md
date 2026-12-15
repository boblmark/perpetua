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

## 2026-12-12 00:19 CST — DEGRADED (exit=1)
- dispatcher 8740: OK (HTTP 401)
- queue: CONFIRMED — 认领卡死 claimed=1，最老认领 4786 分钟前（>360 分钟），消费者未写回
- geminigen: SUSPECT — 探针打不开页面，无法定论会话状态
- arena: CONFIRMED — arena.ai/video 被登录/付费墙拦截（不可用）
- H3: CONFIRMED — https://receipt-three-enrollment-friends.trycloudflare.com/mcp 返回 HTTP 000（待验证）
- vids: SUSPECT — 配额恢复日期 2026-11-01 已到，需重新实测
- builtin: SUSPECT — 无 24h 内成功出片记录，状态未知
- qc_heartbeat: OK — 心跳正常（窗口内 2 条，0 异常）
- alert: null
2026-12-12 00:19 CST DEGRADED exit=1 | dispatcher OK (8740 401) | queue CONFIRMED 认领卡死 claimed=1 最老 4786min | geminigen SUSPECT (探针打不开页面，无法定论会话状态；较 00:00 无变化) | arena CONFIRMED 登录/付费墙 | h3 CONFIRMED HTTP 000 | vids SUSPECT | builtin SUSPECT | qc_heartbeat OK (窗口内 2 条 0 异常；较 00:00 无变化) | alert=null
- 与 00:00 轮相比：无状态变化，仅卡死认领时长 +20 分钟（同一 1101a 486930 孤儿认领，累计 4786 分钟≈79.8 小时）。只读探针，未提交任务、未改队列。
2026-12-12 00:29 CST DEGRADED exit=1 | dispatcher OK (8740 401) | queue CONFIRMED 认领卡死 claimed=1 最老 4796min | geminigen SUSPECT (探针打不开页面，无法定论会话状态；较 00:19 无变化) | arena CONFIRMED 登录/付费墙 | h3 CONFIRMED HTTP 000 | vids SUSPECT | builtin SUSPECT | qc_heartbeat OK (窗口内 2 条 0 异常) | alert=null
- 与 00:19 轮相比：无状态变化，仅卡死认领时长 +10 分钟（同一 1101a 486930 孤儿认领，累计 4796 分钟≈80.0 小时）。只读探针，未提交任务、未改队列。

## 2026-12-12 00:49 CST — DEGRADED (exit=1)
- dispatcher 8740: OK (HTTP 401)
- queue: CONFIRMED — 认领卡死 claimed=1，最老认领 4816 分钟前（>360 分钟），消费者未写回
- geminigen: SUSPECT — 探针打不开页面，无法定论会话状态
- arena: CONFIRMED — arena.ai/video 被登录/付费墙拦截（不可用）
- H3: CONFIRMED — https://receipt-three-enrollment-friends.trycloudflare.com/mcp 返回 HTTP 000（待验证）
- vids: SUSPECT — 配额恢复日期 2026-11-01 已到，需重新实测
- builtin: SUSPECT — 无 24h 内成功出片记录，状态未知
- qc_heartbeat: OK — 心跳正常（窗口内 2 条，0 异常）
- alert: null
2026-12-12 00:49 CST DEGRADED exit=1 | dispatcher OK (8740 401) | queue CONFIRMED 认领卡死 claimed=1 最老 4816min | geminigen SUSPECT (探针打不开页面，无法定论会话状态；较 00:29 无变化) | arena CONFIRMED 登录/付费墙 | h3 CONFIRMED HTTP 000 | vids SUSPECT | builtin SUSPECT | qc_heartbeat OK (窗口内 2 条 0 异常) | alert=null
- 与 00:29 轮相比：无状态变化，仅卡死认领时长 +20 分钟（同一 1101a 486930 孤儿认领，累计 4816 分钟≈80.3 小时）。只读探针，未提交任务、未改队列。

## 2026-12-12 02:02 CST — DEGRADED (exit=1)
- dispatcher 8740: OK (HTTP 401)
- queue: CONFIRMED — 认领卡死 claimed=1，最老认领 4888 分钟前（>360 分钟），消费者未写回
- geminigen: SUSPECT — 探针打不开页面，无法定论会话状态
- arena: CONFIRMED — arena.ai/video 被登录/付费墙拦截（不可用）
- H3: CONFIRMED — https://receipt-three-enrollment-friends.trycloudflare.com/mcp 返回 HTTP 000（待验证）
- vids: SUSPECT — 配额恢复日期 2026-11-01 已到，需重新实测
- builtin: SUSPECT — 无 24h 内成功出片记录，状态未知
- qc_heartbeat: SUSPECT — 探针异常 2 项（窗口内 4 条，最新 error：probes_failed=1 collect 轮次探针异常）；任务体 ok 心跳不得掩盖
- alert: null
2026-12-12 02:02 CST DEGRADED exit=1 | dispatcher OK (8740 401) | queue CONFIRMED 认领卡死 claimed=1 最老 4888min | geminigen SUSPECT (探针打不开页面，无法定论会话状态；较 00:49 无变化) | arena CONFIRMED 登录/付费墙 | h3 CONFIRMED HTTP 000 | vids SUSPECT | builtin SUSPECT | qc_heartbeat SUSPECT (窗口内 4 条，2 项异常，probes_failed=1；较 00:49 OK 翻回 SUSPECT) | alert=null
- 与 00:49 轮相比：qc_heartbeat 由 OK 翻回 SUSPECT（collect 轮次探针异常复现）；其余无状态变化，仅卡死认领时长 +72 分钟（同一 1101a 486930 孤儿认领，累计 4888 分钟≈81.5 小时）。只读探针，未提交任务、未改队列。

## 2026-12-12 02:19 CST — DEGRADED (exit=1)
- dispatcher 8740: OK (HTTP 401)
- queue: CONFIRMED — 认领卡死 claimed=1，最老认领 4906 分钟前（>360 分钟），消费者未写回
- geminigen: OK — 会话活（200 已认证，免费档）
- arena: CONFIRMED — arena.ai/video 被登录/付费墙拦截（不可用）
- H3: CONFIRMED — https://receipt-three-enrollment-friends.trycloudflare.com/mcp 返回 HTTP 000（待验证）
- vids: SUSPECT — 配额恢复日期 2026-11-01 已到，需重新实测
- builtin: SUSPECT — 无 24h 内成功出片记录，状态未知
- qc_heartbeat: OK — 心跳正常（窗口内 2 条，0 异常）
- alert: null
2026-12-12 02:19 CST DEGRADED exit=1 | dispatcher OK (8740 401) | queue CONFIRMED 认领卡死 claimed=1 最老 4906min | geminigen OK (200 已认证免费档；较 02:02 SUSPECT 恢复) | arena CONFIRMED 登录/付费墙 | h3 CONFIRMED HTTP 000 | vids SUSPECT | builtin SUSPECT | qc_heartbeat OK (窗口内 2 条 0 异常；较 02:02 SUSPECT 恢复) | alert=null
- 与 02:02 轮相比：geminigen 由 SUSPECT 恢复为 OK（会话已认证），qc_heartbeat 由 SUSPECT 恢复为 OK；其余无状态变化，仅卡死认领时长 +18 分钟（同一 1101a 486930 孤儿认领，累计 4906 分钟≈81.8 小时）。只读探针，未提交任务、未改队列。
2026-12-12 02:39 CST DEGRADED exit=1 | dispatcher OK (8740 401) | queue CONFIRMED 认领卡死 claimed=1 最老 4926min | geminigen OK (200 已认证免费档) | arena CONFIRMED 登录/付费墙 | h3 CONFIRMED HTTP 000 | vids SUSPECT | builtin SUSPECT | qc_heartbeat OK (窗口内 2 条 0 异常) | alert=null
- 与 02:19 轮相比：无状态变化，仅卡死认领时长 +20 分钟（同一 1101a 486930 孤儿认领，累计 4926 分钟≈82.1 小时）。只读探针，未提交任务、未改队列。
2026-12-12 02:49 CST DEGRADED exit=1 | dispatcher OK (8740 401) | queue CONFIRMED 认领卡死 claimed=1 最老 4936min | geminigen SUSPECT 探针打不开页面（较 02:19/02:39 的 OK 回落） | arena CONFIRMED 登录/付费墙 | h3 CONFIRMED HTTP 000 | vids SUSPECT | builtin SUSPECT | qc_heartbeat OK (窗口内 2 条 0 异常) | alert=null
- 与 02:39 轮相比：仅 geminigen 由 OK 回落为 SUSPECT（探针打不开页面，无法定论会话状态）；其余无状态变化，卡死认领时长 +10 分钟（同一 1101a 486930 孤儿认领，累计 4936 分钟≈82.3 小时）。只读探针，未提交任务、未改队列。

## 2026-12-12 03:09 CST — DEGRADED exit=1, alert=null
- dispatcher 8740 OK (HTTP 401); qc 心跳 OK（窗口内 2 条，0 异常）。
- queue CONFIRMED：孤儿认领 486930 卡死 4956 分钟（02:59 轮 4946 分钟，+10 分钟，同一认领未动）。
- arena CONFIRMED 登录/付费墙；H3 CONFIRMED HTTP 000；geminigen/vids/builtin 均为 SUSPECT（与 02:59 轮一致，无变化）。

## 2026-12-12 03:19 CST — DEGRADED exit=1, alert=null
- dispatcher 8740 OK (HTTP 401); qc 心跳 OK（窗口内 2 条，0 异常）。
- queue CONFIRMED：孤儿认领 486930 卡死 4966 分钟（03:09 轮 4956 分钟，+10 分钟，同一认领未动）。
- arena CONFIRMED 登录/付费墙；H3 CONFIRMED HTTP 000；geminigen/vids/builtin 均为 SUSPECT（与 03:09 轮一致，无变化）。

## 2026-12-12 03:29 CST — DEGRADED exit=1, alert=null
- dispatcher 8740 OK (HTTP 401); qc 心跳 OK（窗口内 2 条，0 异常）。
- queue CONFIRMED：孤儿认领 486930 卡死 4976 分钟（03:19 轮 4966 分钟，+10 分钟，同一认领未动）。
- arena CONFIRMED 登录/付费墙；H3 CONFIRMED HTTP 000；geminigen/vids/builtin 均为 SUSPECT（与 03:19 轮一致，无变化）。

## 2026-12-12 04:19 CST — DEGRADED exit=1, alert=null
- dispatcher 8740 OK (HTTP 401); geminigen/vids/builtin 均为 SUSPECT（与 03:29 轮一致，无变化）。
- queue CONFIRMED：孤儿认领 486930 卡死 5026 分钟（03:29 轮 4976 分钟，+50 分钟，同一认领未动，≈83.8 小时）。
- arena CONFIRMED 登录/付费墙；H3 CONFIRMED HTTP 000。
- qc_heartbeat 由 OK 回落为 SUSPECT（窗口内 4 条，2 项探针异常，最新 error：probes_failed=1 collect 轮次探针异常；任务体 ok 心跳不得掩盖）——本轮唯一状态变化。
- 只读探针，未提交任务、未改队列。

## 2026-12-12 05:39 CST — DEGRADED exit=1, alert=null
- dispatcher 8740 OK (HTTP 401); geminigen/vids/builtin 均为 SUSPECT（与 04:19 轮一致，无变化；geminigen 探针打不开页面，无法定论会话状态）。
- queue CONFIRMED：孤儿认领 486930 卡死 5106 分钟（04:19 轮 5026 分钟，+80 分钟，同一认领未动，≈85.1 小时）。
- arena CONFIRMED 登录/付费墙；H3 CONFIRMED HTTP 000。
- qc_heartbeat 由 SUSPECT 恢复为 OK（窗口内 2 条，0 异常）——本轮唯一状态变化。
- 只读探针，未提交任务、未改队列。

## 2026-12-12 05:49 CST — DEGRADED exit=1, alert=null
- dispatcher 8740 OK (HTTP 401); qc 心跳 OK（窗口内 2 条，0 异常）。
- queue CONFIRMED：孤儿认领 486930 卡死 5116 分钟（05:39 轮 5106 分钟，+10 分钟，同一认领未动，≈85.3 小时）。
- arena CONFIRMED 登录/付费墙；H3 CONFIRMED HTTP 000；geminigen/vids/builtin 均为 SUSPECT（与 05:39 轮一致，无变化）。
- 只读探针，未提交任务、未改队列。

## 2026-12-12 05:59 CST — DEGRADED exit=1, alert=null
- dispatcher 8740 OK (HTTP 401); geminigen 由 SUSPECT 恢复为 OK（会话活，200 已认证，免费档）——本轮变化之一。
- queue CONFIRMED：孤儿认领 486930 卡死 5126 分钟（05:49 轮 5116 分钟，+10 分钟，同一认领未动，≈85.4 小时）。
- arena CONFIRMED 登录/付费墙；H3 CONFIRMED HTTP 000。
- qc_heartbeat 由 OK 回落为 SUSPECT（窗口内 4 条，2 项探针异常，最新 error：probes_failed=1 collect 轮次探针异常；任务体 ok 心跳不得掩盖）——本轮变化之二（与 04:19 轮同态）。
- vids/builtin 均为 SUSPECT（与 05:49 轮一致，无变化）。
- 只读探针，未提交任务、未改队列。

## 2026-12-12 06:09 CST — DEGRADED exit=1, alert=null
- dispatcher 8740 OK (HTTP 401); geminigen 由 OK（05:59 轮，会话活 200 已认证）回落为 SUSPECT（探针打不开页面，无法定论会话状态）——本轮变化之一。
- queue CONFIRMED：孤儿认领 486930 卡死 5136 分钟（05:59 轮 5126 分钟，+10 分钟，同一认领未动，≈85.6 小时）。
- arena CONFIRMED 登录/付费墙；H3 CONFIRMED HTTP 000。
- qc_heartbeat 仍为 SUSPECT（窗口内 4 条，2 项探针异常，最新 error：probes_failed=1 collect 轮次探针异常；任务体 ok 心跳不得掩盖）——与 05:59 轮同态，无变化。
- vids/builtin 均为 SUSPECT（与 05:59 轮一致，无变化）。
- 只读探针，未提交任务、未改队列。

## 2026-12-12 06:29 CST — DEGRADED exit=1, alert=null
- dispatcher 8740 OK (HTTP 401); geminigen 由 SUSPECT（06:09 轮，探针打不开页面）恢复为 OK（会话活，200 已认证，免费档）——本轮变化之一（geminigen 在 OK/SUSPECT 间来回翻，已是第三次翻转）。
- queue CONFIRMED：孤儿认领 486930 卡死 5156 分钟（06:09 轮 5136 分钟，+20 分钟，同一认领未动，≈85.9 小时）。
- arena CONFIRMED 登录/付费墙；H3 CONFIRMED HTTP 000。
- qc_heartbeat 仍为 SUSPECT（窗口内 4 条，2 项探针异常，最新 error：probes_failed=1 collect 轮次探针异常；任务体 ok 心跳不得掩盖）——与 05:59/06:09 轮同态，无变化。
- vids/builtin 均为 SUSPECT（与 06:09 轮一致，无变化）。
- 只读探针，未提交任务、未改队列。

## 2026-12-12 07:09 CST — DEGRADED exit=1, alert=null
- dispatcher 8740 OK (HTTP 401); geminigen OK（会话活，200 已认证，免费档）——与 06:29 轮一致，无变化。
- queue CONFIRMED：孤儿认领卡死 5196 分钟（06:29 轮 5156 分钟，+40 分钟，同一认领未动，≈86.6 小时；与此前 486930 同龄）。
- arena CONFIRMED 登录/付费墙；H3 CONFIRMED HTTP 000。
- qc_heartbeat 由 SUSPECT（06:29 轮，窗口内 4 条，2 项探针异常）恢复为 OK（窗口内 2 条，0 异常）——本轮变化。
- vids/builtin 均为 SUSPECT（与 06:29 轮一致，无变化）。
- 只读探针，未提交任务、未改队列。

## 2026-12-12 07:29 CST — DEGRADED exit=1, alert=null
- dispatcher 8740 OK (HTTP 401); geminigen OK（会话活，200 已认证，免费档）——与 07:09 轮一致，无变化。
- queue CONFIRMED：孤儿认领卡死 5216 分钟（07:09 轮 5196 分钟，+20 分钟，同一认领未动，≈86.9 小时；与此前 486930 同龄）。
- arena CONFIRMED 登录/付费墙；H3 CONFIRMED HTTP 000。
- qc_heartbeat OK（窗口内 2 条，0 异常）——与 07:09 轮一致，无变化。
- vids/builtin 均为 SUSPECT（与 07:09 轮一致，无变化）。
- 只读探针，未提交任务、未改队列。

## 2026-12-12 07:39 CST（exit=1，DEGRADED，alert=null）
- dispatcher OK（8740 HTTP 401）；geminigen OK（200 已认证，免费档）。
- queue CONFIRMED：认领卡死：claimed=1，最老认领 5226 分钟前（>360 分钟），消费者未写回（07:09 轮 5216 分钟，+10 分钟，同一认领未动，≈87.1 小时；即 1101a 的 486930，mcp-b 处置待用户拍板）。
- arena CONFIRMED 登录/付费墙；H3 CONFIRMED HTTP 000（trycloudflare 地址）。
- qc_heartbeat OK（窗口内 2 条，0 异常）。
- vids/builtin 均为 SUSPECT（vids 配额恢复日 2026-11-01 已到需重测；builtin 无 24h 内成功出片记录）。
- 只读探针，未提交任务、未改队列。

## 2026-12-12 10:20 CST（exit=1，DEGRADED，alert=null）
- dispatcher OK（8740 HTTP 401）；geminigen 由 OK（07:39 轮，200 已认证）翻为 SUSPECT（探针打不开页面，无法定论会话状态）——本轮变化，geminigen 在 OK/SUSPECT 间反复翻转。
- queue CONFIRMED：认领卡死 claimed=1，最老认领 5386 分钟前（07:39 轮 5226 分钟，+160 分钟，同一认领未动，≈89.8 小时；即 1101a 的 486930，mcp-b 处置待用户拍板）。
- arena CONFIRMED 登录/付费墙；H3 CONFIRMED HTTP 000（trycloudflare 地址）。
- qc_heartbeat OK（窗口内 2 条，0 异常）。
- vids/builtin 均为 SUSPECT（vids 配额恢复日 2026-11-01 已到需重测；builtin 无 24h 内成功出片记录）。
- 只读探针，未提交任务、未改队列。

## 2026-12-12 11:29 CST（exit=1，DEGRADED，alert=null）
- dispatcher OK（8740 HTTP 401）；geminigen 由 SUSPECT（10:20 轮）翻回 OK（200 已认证，免费档）。
- queue CONFIRMED：认领卡死 claimed=1，最老认领 5456 分钟前（10:20 轮 5386 分钟，+70 分钟，同一认领未动，≈90.9 小时；即 1101a 的 486930，mcp-b 处置待用户拍板）。
- arena CONFIRMED 登录/付费墙；H3 CONFIRMED HTTP 000（trycloudflare 地址）。
- qc_heartbeat OK（窗口内 2 条，0 异常）。
- vids/builtin 均为 SUSPECT（vids 配额恢复日 2026-11-01 已到需重测；builtin 无 24h 内成功出片记录）。
- 只读探针，未提交任务、未改队列。

## 2026-12-12 13:10 CST dispatch-lifeline-watch
- overall DEGRADED，exit=1，alert=null（无 DOWN）。
- dispatcher OK：8740 HTTP 401。
- queue CONFIRMED：认领卡死 claimed=1，最老认领 5556 分钟前（12:40 轮 5526 分钟，同一认领未动）。
- geminigen SUSPECT：探针打不开页面，无法定论会话状态。
- arena CONFIRMED 登录/付费墙；H3 CONFIRMED HTTP 000。
- vids/builtin 均为 SUSPECT（vids 配额恢复日 2026-11-01 已到需重测；builtin 无 24h 内成功出片记录）。
- qc_heartbeat OK（窗口内 2 条，0 异常）。
- 只读探针，未提交任务、未改队列。

## 2026-12-12 14:39 CST DEGRADED (exit=1, alert=null)
- dispatcher OK (8740 HTTP 401); geminigen OK (200 已认证, 免费档); qc_heartbeat OK (窗口内 2 条, 0 异常).
- queue CONFIRMED: claimed=1, 最老认领 5646 分钟前 (>360), 消费者未写回.
- arena CONFIRMED: arena.ai/video 登录/付费墙拦截.
- h3 CONFIRMED: trycloudflare 地址 HTTP 000 (待验证).
- vids SUSPECT (配额恢复日 2026-11-01 已到需重测); builtin SUSPECT (无 24h 内成功出片记录).
- 只读探针, 未提交任务、未改队列.
- 2026-12-12 14:49 CST DEGRADED exit=1 alert=null dispatcher OK(401) geminigen OK qc OK; queue CONFIRMED claimed=1 oldest 5656min; arena CONFIRMED login/paywall; h3 CONFIRMED HTTP000; vids SUSPECT quota-date passed; builtin SUSPECT no 24h success
- 2026-12-12 16:49 CST DEGRADED exit=1 alert=null dispatcher OK(401) geminigen OK(200) qc OK(2条0异常); queue CONFIRMED claimed=1 oldest 5776min; arena CONFIRMED login/paywall; h3 CONFIRMED HTTP000; vids SUSPECT quota-date passed; builtin SUSPECT no 24h success; read-only, no task submitted, queue untouched
- 2026-12-12 17:29 CST DEGRADED exit=1 alert=null dispatcher OK(401) geminigen OK(200); queue CONFIRMED claimed=1 oldest 5816min; arena CONFIRMED login/paywall; h3 CONFIRMED HTTP000; vids SUSPECT quota-date passed; builtin SUSPECT no 24h success; qc_heartbeat SUSPECT 2 errors in window (4 entries, probes_failed=1); read-only, no task submitted, queue untouched
- 2026-12-12 17:40 CST dispatch-lifeline-watch: DEGRADED exit=1 alert=null; dispatcher OK (8740 HTTP 401), geminigen OK; queue CONFIRMED claimed=1 oldest 5826min; arena CONFIRMED login/paywall, h3 CONFIRMED HTTP 000; vids/builtin/qc_heartbeat SUSPECT. Read-only, no tasks submitted, queue unchanged.
2026-12-12 19:00 CST DEGRADED exit=1 dispatcher=OK queue=CONFIRMED(claimed=1,5906m) geminigen=OK arena=CONFIRMED(login/paywall) h3=CONFIRMED(HTTP000) vids=SUSPECT builtin=SUSPECT qc=OK alert=null
2026-12-12 22:10 CST DEGRADED exit=1 alert=null dispatcher=OK(8740 HTTP401) geminigen=OK(200已认证免费档) queue=CONFIRMED(claimed=1,oldest=6096m>360,消费者未写回) arena=CONFIRMED(登录/付费墙) h3=CONFIRMED(HTTP000 trycloudflare) vids=SUSPECT(配额恢复日2026-11-01已到需重测) builtin=SUSPECT(无24h成功出片) qc_heartbeat=SUSPECT(窗口4条,2项异常,probes_failed=1) read-only,no task submitted,queue untouched
- 2026-12-13 00:19 CST dispatch-lifeline-watch: exit=1 DEGRADED, alert=null. dispatcher OK (8740 HTTP 401); queue CONFIRMED claimed=1 oldest 6226min (>360, consumer no writeback); geminigen SUSPECT probe page won't open; arena CONFIRMED login/paywall; h3 CONFIRMED HTTP 000; vids SUSPECT quota date 2026-11-01 passed, retest needed; builtin SUSPECT no success in 24h; qc_heartbeat SUSPECT 2 anomalies/4 in window, latest probes_failed=1.
## 2026-12-13 01:29 CST DEGRADED (exit=1, alert=null)
- dispatcher OK (8740 HTTP 401); qc_heartbeat OK (2条,0异常)
- queue CONFIRMED: claimed=1, 最老认领 6296 分钟前 (>360), 消费者未写回
- arena CONFIRMED: arena.ai/video 登录/付费墙拦截; h3 CONFIRMED: trycloudflare 地址 HTTP 000 待验证
- geminigen SUSPECT: 探针打不开页面无法定论; vids SUSPECT: 配额恢复日 2026-11-01 已到需重测; builtin SUSPECT: 无24h成功出片记录
2026-12-13 07:09 CST DEGRADED exit=1 alert=null dispatcher=OK queue=CONFIRMED claimed=1 oldest=6636min geminigen=SUSPECT arena=CONFIRMED(login/paywall) h3=CONFIRMED(HTTP000) vids=SUSPECT builtin=SUSPECT qc=OK
2026-12-13 09:30 CST DEGRADED exit=1 alert=null dispatcher=OK(8740 HTTP401) geminigen=OK(200已认证免费档) queue=CONFIRMED(claimed=1,oldest=6776m>360,消费者未写回) arena=CONFIRMED(登录/付费墙) h3=CONFIRMED(HTTP000 trycloudflare) vids=SUSPECT(配额恢复日2026-11-01已到需重测) builtin=SUSPECT(无24h成功出片) qc_heartbeat=OK(窗口2条,0异常) read-only,no task submitted,queue untouched
- 2026-12-13 10:39 CST exit=1 DEGRADED alert=null: dispatcher OK(8740 HTTP401); queue CONFIRMED claimed=1 最老认领6846分钟未写回; geminigen OK(200免费档); arena CONFIRMED 登录/付费墙; H3 CONFIRMED HTTP000; vids SUSPECT 配额恢复日2026-11-01已到待实测; builtin SUSPECT 24h无成功出片; qc_heartbeat SUSPECT 探针异常2项/窗口4条.
- 2026-12-13 17:30 CST dispatch_health exit=1 DEGRADED alert=null; dispatcher OK (8740 HTTP 401), qc_heartbeat OK; queue CONFIRMED claimed=1 oldest 7256min; arena CONFIRMED login/paywall; h3 CONFIRMED HTTP 000; geminigen/vids/builtin SUSPECT.
- 2026-12-13 19:00 CST dispatch_health exit=1 DEGRADED alert=null; dispatcher OK (8740 HTTP 401), qc_heartbeat OK (2条0异常); queue CONFIRMED claimed=1 oldest 7346min consumer no writeback; arena CONFIRMED login/paywall; h3 CONFIRMED HTTP 000; geminigen SUSPECT probe page wont open; vids SUSPECT quota date 2026-11-01 passed retest needed; builtin SUSPECT no 24h success. Read-only, no task submitted, queue untouched.
- 2026-12-14 03:09 CST dispatch_health exit=1 DEGRADED alert=null; dispatcher OK (8740 HTTP 401); queue CONFIRMED claimed=1 oldest 7836min consumer no writeback; geminigen OK (200 authenticated free tier); arena CONFIRMED login/paywall; h3 CONFIRMED HTTP 000; vids SUSPECT quota recovery date 2026-11-01 passed, retest needed; builtin SUSPECT no 24h success record; qc_heartbeat OK (2 in window, 0 anomalies). Read-only, no task submitted, queue untouched.
- 2026-12-14 09:39 CST exit=1 DEGRADED alert=null: dispatcher OK(8740 HTTP401); queue CONFIRMED claimed=1 oldest 8226min; geminigen OK; arena CONFIRMED login/paywall; h3 CONFIRMED HTTP000; vids SUSPECT quota date passed need retest; builtin SUSPECT no 24h success; qc_heartbeat OK(2,0 anomaly)
2026-12-14T13:32+08:00 DEGRADED exit=1 dispatcher=OK queue=CONFIRMED(claimed=1,oldest=8458m) geminigen=SUSPECT arena=CONFIRMED(login/paywall) h3=CONFIRMED(HTTP000) vids=SUSPECT builtin=SUSPECT qc=OK alert=null
- 2026-12-14 18:09 CST exit=1 DEGRADED alert=null: dispatcher OK(8740 HTTP401); queue CONFIRMED claimed=1 oldest=8736min consumer no writeback; geminigen OK(200 authenticated free tier); arena CONFIRMED login/paywall; h3 CONFIRMED HTTP000; vids SUSPECT quota date 2026-11-01 passed need retest; builtin SUSPECT no 24h success; qc_heartbeat SUSPECT 2 anomalies/3 in window probes_failed=1. Read-only, no task submitted, queue untouched.
- 2026-12-14 19:20 CST DEGRADED exit=1 alert=null: dispatcher OK(401), geminigen OK, qc OK; queue CONFIRMED claimed=1 oldest 8806min; arena CONFIRMED login/paywall; h3 CONFIRMED HTTP000; vids SUSPECT (quota date 2026-11-01 passed, retest needed); builtin SUSPECT (no success in 24h)
