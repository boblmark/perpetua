# 语音指令清单

下表是快照 `assets/voice_executor.py` 里 `COMMAND_MAP` 的映射。生产 jobs 定义会变，执行前逐个核对当前任务的实际命令和副作用，不要按这张表假设任务性质。

## 识别流程

1. Gemini Live 返回用户语音转写（`inputTranscription`）
2. 感知服务器显示转写并写入 `voice_commands.jsonl`，只有通过 token 鉴权的连接能入队
3. `voice_executor.py` 每 2 秒扫队列，先关键词匹配 `COMMAND_MAP`，匹配不上再用 LLM 理解意图映射到任务。LLM 走调度器的 model_router 配置，快照注释里写的是 agnes-2.5-flash，以当前配置为准，不要硬编码模型名
4. LLM 返回的任务 ID 和转写里出现的任务名都必须过白名单。白名单外的任务一律拒绝，不要因为 jobs 文件里有这个任务就执行。`mode` 为 manual 的任务也拒绝自动执行
5. 执行的是 jobs.yaml 里该任务的 `command`，经 shell 运行，120 秒超时。所以白名单审计看的是这条命令的真实副作用，不是任务名
6. 执行后核对退出码，退出码非零就报失败。每条指令都要回写 processed 记录，包括任务和购物分支，缺了会在执行器重启时重跑

购物意图只记录为待确认，不下单、不付款。用户确认具体商品和价格后，再走正常购物流程。

## 快照里的 16 个映射

不要把这 16 个任务统称只读。备份、评论回复、死数据清理、队列回收、管线编排这类任务可能写数据或对外动作。语音指令只限只读任务，写操作和对外动作的任务进白名单须用户对该任务明确批准，逐个核对当前 jobs 定义后再决定是否保留。

| 说什么 | 执行任务 | 说明 |
|--------|----------|------|
| 检查OA / OA状态 | shadow-oa-watchdog | OA 控制台是否正常 |
| 检查MCP | shadow-mcp-watchdog | MCP 服务状态 |
| 发布健康 | shadow-publish-health | 发布量三项指标 |
| 矩阵 | shadow-matrix-sync-show | 八平台矩阵同步状态 |
| 队列 | shadow-queue-lease-reaper | 任务队列 |
| 死状态 | dead-state-watchdog | 卡死的任务 |
| 备份 | sqlite-hourly-backup | 备份数据库 |
| 死数据 | shadow-dead-data-sweep | 死数据检查 |
| 决策 | shadow-decision-watchdog | 议会决策检查 |
| 议会 | shadow-council-auto-watch | 议会自动执行 |
| 每日指标 | shadow-daily-metrics | 每日指标 |
| 管线 | shadow-pipeline-orchestrator | 管线编排 |
| 零播放 | zero-view-watch | 零播放视频 |
| 趋势 | trend-spike-watch | 趋势热点 |
| 评论 | comment-reply-batch-am | 评论回复 |
| 竞品 | competitor-breakout-watch | 竞品动态 |

## 非指令走聊天模式

关键词和 LLM 都匹配不上时走聊天回复，结合最近视觉上下文。聊天分支同样要回写 processed。

## 扩展新指令

先审计新任务的实际命令、副作用和退出码含义，确认适合语音触发后再加。写操作和对外动作的任务须用户对该任务明确批准后才能加。不要把整个 jobs 文件开放给语音。

在生产副本的 `COMMAND_MAP` 加一行映射，同时在 LLM prompt 的可用任务列表和中文名映射里加上，三处一致才算接好：

```python
"关键词": "jobs.yaml中的任务id",
```

加完用无害方式验证：说出关键词后指令进队列、processed 有记录、退出码如实回报。涉及写数据或对外动作的任务，验证前先确认不会误触发真实动作。
