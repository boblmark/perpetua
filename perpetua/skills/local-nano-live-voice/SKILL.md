# nanoMuse 实时语音

## 先分清现状和快照

- 把 `assets/` 当 2026-10-12 的调试快照，不要当生产源码。生产感知服务器后来加了会话和全双工控制器，和快照已经不一致。

- 部署或改代码前先 diff 生产副本和快照，逐文件确认哪边新。禁止整包覆盖生产目录，快照覆盖会丢掉生产后加的模块。

- 先直探再下结论。本地看 18736 感知 WebSocket、18737 Web UI、18738 桥接隧道口是否监听，VPS 侧看 18738 桥接进程和 ready 帧探针，公网再看 HTTPS 页面和 `/ws`。

- 本地健康而公网 502 时先按隧道滞后处理，等几分钟复测。不要因为公网 502 就重拉本地服务。

- 桥接器在 VPS 上没有 systemd unit 时，VPS 重启后它不会自起。是否给它加 unit 是用户的决定，未定前不要擅自改成裸 nohup 之外的形态，也不要假装它能自恢复。

## 架构

- 手机浏览器经 HTTPS 和 WSS 到 VPS nginx，再经 SSH 隧道回 VM。18737 是 Web UI，18736 是感知 WebSocket。

- 感知服务器把浏览器音频转成 16kHz PCM，经本地 18738 隧道口送 VPS 桥接器，桥接器再连 Gemini Live，24kHz 音频和转写原路返回。

- 用户转写同时写入语音指令队列，执行器映射到白名单任务后运行，结果经 speak 队列广播回浏览器。摄像头帧在 Live 模式下直送 Gemini，传统模式下走图像理解模型。前端支持前后镜头切换和连续对话模式。

## 安全门

- 给感知 WebSocket 设 `NANO_VOICE_TOKEN` 后再对外。浏览器第一条消息发 auth，token 只存用户设备浏览器里，不写进页面源码、聊天或记忆。

- 没设 token 时指令入队是 fail closed，只适合本机调试。`NANO_VOICE_ALLOW_UNAUTHENTICATED=1` 只许在完全隔离的本机环境临时用，公网入口存在时禁止打开。

- 反向隧道只绑 VPS 的 127.0.0.1，让 nginx 做唯一公网入口。禁止 `-R 0.0.0.0:...`，那会绕过 nginx 的 TLS 和访问控制直达感知服务器。

- 语音只能触发执行器白名单里的任务。LLM 返回的任务 ID 和转写里出现的任务名都必须过白名单，白名单外的任务一律拒绝，不要因为 jobs 文件里有这个任务就执行。

- 不要把这 16 个任务统称只读。备份、评论回复、死数据清理、队列回收、管线编排这类任务可能写数据或对外动作。语音指令只限只读任务，写操作和对外动作的任务进白名单须用户对该任务明确批准，逐个核对当前 jobs 定义后再决定是否保留。

- 购物意图只记录为待确认，不下单、不付款。用户确认具体商品和价格后，再走正常购物流程。

- Gemini 桥接 key 由用户亲自放到 VPS 的 key 文件，权限 600，目录 700。保险库里的连接器凭据不能提取出来填这个文件，也不要让用户把 key 贴进聊天。

- 每条指令处理完都要回写 processed 记录，包括任务和购物分支。只写聊天分支时，执行器重启会把旧指令全部重跑一遍。

## 部署和验证

- 优先复用已有的 systemd unit 管感知服务器和 Web UI，重启走 `systemctl restart`。禁止在含目标字样的同一条命令里用宽泛 `pkill -f`，先列 PID 再精确停。

- 改生产文件前先备份，改完逐腿验证。本地端口监听、隧道口监听、VPS 桥接 ready、公网 HTTPS 200、浏览器 auth 通过、麦克风转写出现、指令进队列且 processed 有记录，缺一腿不算通。

- 验证指令执行时用无害的白名单状态任务，并核对退出码。退出码非零就报失败，不要因为输出里有 200 字样就报一切正常。

- 部署前核对当前可用的 Gemini Live 模型名。快照里的预览模型可能已退役，用 `GEMINI_LIVE_MODEL` 覆盖，不要改代码硬编码新名字后就不管了。

- 依赖装进独立 venv 并记录版本。不要在系统 Python 里裸装未固定版本的包，尤其不要以 root 身份装。

## 故障排查

- 先分层定位。页面打不开查 nginx 和 18737，页面开但连不上查 `/ws` 和 18736，auth 失败查 token 是否一致，连接通但没声音查桥接 ready 和音频队列，指令没执行查队列、processed 和执行器进程。

- 桥接日志里约每 15 秒一次的 session 关闭在没有活跃客户端时是空闲会话行为，不要误判成隧道故障。判桥接活只认 VPS 侧监听、进程和 ready 帧。

- 移动端没声音先查 AudioContext 是否被挂起和音频队列是否卡住，细节见 [references/troubleshooting.md](references/troubleshooting.md)。

- 摄像头或麦克风被拒是浏览器站点权限问题，引导用户在地址栏站点设置里放行后刷新，不要反复改服务端代码。

## References

- [references/deployment.md](references/deployment.md) holds the deployment steps, tunnel and nginx setup, and the port list. Open it with `muse.read` before deploying or changing tunnels.

- [references/voice_commands.md](references/voice_commands.md) holds the 16 snapshot command mappings and how to extend them. Open it with `muse.read` before changing the voice whitelist.

- [references/troubleshooting.md](references/troubleshooting.md) holds the layered fault checks and known audio, tunnel, and permission fixes. Open it with `muse.read` when a leg of the chain fails.

- `assets/gemini_live_bridge.py` is the VPS bridge snapshot, `assets/perception_server.py` and `assets/live_bridge_client.py` and `assets/voice_executor.py` are the VM perception and executor snapshot, and `assets/index.html` is the phone web UI snapshot. Open them with `muse.read` to diff against production before any deploy, never to overwrite it.

## Available connectors

- [custom.legacy-google-gemini](~/workspace/custom-connectors/custom.legacy-google-gemini/CONNECTOR.md) 说明 Gemini 连接器凭据的用途边界，它不能替代 VPS 桥接器自己的 key 文件。

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- 只需要发一条语音消息时用 spoken_audio，不要为单向播报拉起整套 Live 链路。

- 只需要把录音转文字时用 transcribe_recordings，不要让转写顺带触发任务执行。

- 指令范围要扩大时先逐个审计新任务的实际命令和副作用，再加进白名单。不要把整个 jobs 文件开放给语音。
