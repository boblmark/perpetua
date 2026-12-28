# 故障排查

先分层定位。页面打不开查 nginx 和 18737，页面开但连不上查 `/ws` 和 18736，auth 失败查 token 是否一致，连接通但没声音查桥接 ready 和音频队列，指令没执行查队列、processed 和执行器进程。本地健康而公网 502 时先按隧道滞后处理，等几分钟复测，不要重拉本地服务。

## 音频队列卡住（N 块待播）

**现象**：日志刷 "Live 音频块已加入队列 (N 待播)"，N 越来越大，没声音。

**原因**：移动端 AudioContext 被浏览器挂起，`source.start()` 静默失败，`onended` 不触发，`liveIsPlaying` 卡死。

**修复**：`playNextLiveChunk()` 开头加：

```js
if (liveAudioCtx.state === 'suspended') {
  liveAudioCtx.resume().catch(() => {});
}
```

并给 `source.start()` 加 try/catch，出错时重置 `liveIsPlaying=false` 继续下一块。改的是生产副本还是快照先 diff 确认，不要整包覆盖。

## 听到了立马挂断 / 一句话没说完就断

**原因**：每个 Gemini 音频块独立播放，多块同时播或每块结束都重启录音。

**修复**：音频块进队列 `liveAudioQueue` 顺序播放，一块播完再播下一块，队列空了才重启录音。

## 摄像头或麦克风 Permission denied

手机浏览器站点权限没给。引导用户在地址栏站点设置里放行麦克风和摄像头，刷新后再试。不要反复改服务端代码。

## Gemini 说无法识别视觉

桥接器没转发视频帧。检查：

1. `gemini_live_bridge.py` 有 `video` 类型处理
2. `perception_server.py` 的 `video_frame` handler 在 Live 模式下调用 `client.send_video()`
3. 前端每 5 秒发 `video_frame`

## 指令没执行

先查执行器进程在不在、队列文件有没有新条目、processed 有没有对应记录。再查 auth 是否通过，没设 token 时指令入队是 fail closed，公网入口存在时不要用 `NANO_VOICE_ALLOW_UNAUTHENTICATED=1` 绕过。

每条指令处理完都要回写 processed 记录，包括任务和购物分支。只写聊天分支时，执行器重启会把旧指令全部重跑一遍。

## 隧道断了

先分清哪条腿断：本地 18736 和 18737、隧道口 18738、VPS 桥接监听和 ready 帧、公网 HTTPS。桥接日志里约每 15 秒一次的 session 关闭在没有活跃客户端时是空闲会话行为，不要误判成隧道故障。判桥接活只认 VPS 侧监听、进程和 ready 帧，本地 TCP 能接不算。

重建反向隧道只绑 VPS 的 127.0.0.1，禁止 `-R 0.0.0.0:...`：

```bash
ssh -R 127.0.0.1:18737:127.0.0.1:18737 <user>@<VPS> -N -f
ssh -R 127.0.0.1:18736:127.0.0.1:18736 <user>@<VPS> -N -f
```

重建前先查现有的保活任务和 systemd unit 是否已经在处理，不要和保活抢着重拉造成双实例。

## NO_PROXY 括号 IPv6 坑

`NO_PROXY` 里 `[::1]` 会被 httpx 报 InvalidURL。改成：

```bash
export NO_PROXY="localhost,127.0.0.1,::1"
```

## 生产重启禁 pkill -f

别在含目标字样的同一条命令里用宽泛 `pkill -f`，pattern 会匹配到执行 shell 自身。优先 `systemctl restart` 已有的 unit。必须手动停时先列 PID，排除自身和父进程，再精确停。
