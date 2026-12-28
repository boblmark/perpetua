# 部署指南

`assets/` 是 2026-10-12 的调试快照，不是生产源码。部署或改代码前先 diff 生产副本和快照，逐文件确认哪边新，禁止整包覆盖生产目录。改生产文件前先备份。

## 前置条件

- VPS 有公网 IP，已配 nginx 和 Let's Encrypt。VM 是本地机器，感知服务器和 Web UI 跑在 VM 上。
- Gemini Live 的 key 由用户亲自放到 VPS 的 key 文件，默认路径 `/etc/gemini-live/key`，可用 `GEMINI_LIVE_KEY_FILE` 覆盖。目录权限 700、文件权限 600，桥接器发现权限更宽会拒绝启动。key 须来自已接受 Google AI Studio Additional Terms 的账号。不要让用户把 key 贴进聊天，也不要从保险库连接器里提取凭据填这个文件。连接器 `custom.legacy-google-gemini` 的凭据不能替代桥接器自己的 key 文件。
- 部署前核对当前可用的 Gemini Live 模型名。快照默认的预览模型可能已退役，用 `GEMINI_LIVE_MODEL` 环境变量覆盖，不要只改代码硬编码。
- 给感知 WebSocket 设 `NANO_VOICE_TOKEN` 后再对外。token 只存用户设备浏览器里，不写进页面源码、聊天或记忆。

## 1. VPS 桥接器

- 依赖装进独立 venv 并记录版本，不要在系统 Python 里以 root 身份裸装未固定版本的包。
- 桥接器只监听 VPS 的 127.0.0.1:18738，不直接对外。
- 优先复用已有的 systemd unit，重启走 `systemctl restart`。桥接器没有 unit 时，VPS 重启后它不会自起，是否加 unit 是用户的决定。未定前如需临时拉起，先取得用户同意并明说它不会自恢复，不要假装已托管。

## 2. VM 感知服务器

- 依赖装进独立 venv 并记录版本。快照用到 websockets 和 faster-whisper，生产副本的依赖以 diff 后的生产代码为准。
- 优先复用已有的 systemd unit 管感知服务器（18736）和 Web UI（18737），重启走 `systemctl restart`。禁止在含目标字样的同一条命令里用宽泛 `pkill -f`，先列 PID 再精确停。
- Web UI 只绑 127.0.0.1，感知服务器只绑 127.0.0.1。公网入口只有 VPS 的 nginx。
- 没设 token 时指令入队是 fail closed，只适合本机调试。`NANO_VOICE_ALLOW_UNAUTHENTICATED=1` 只许在完全隔离的本机环境临时用，公网入口存在时禁止打开。
- 快照里 `NANO_LIVE_MODE` 默认为 1，设 0 走传统模式。生产副本的默认值和模式切换以 diff 后的生产代码为准。
- 重要文件不写 `/tmp`。队列、processed、配置和待部署代码放持久目录，`/tmp` 只放能随时丢的一次性中间产物。

## 3. SSH 隧道

反向隧道只绑 VPS 的 127.0.0.1，让 nginx 做唯一公网入口。禁止 `-R 0.0.0.0:...`，那会绕过 nginx 的 TLS 和访问控制直达感知服务器。

```bash
# VM 到 VPS：桥接器通道，本地 18738 到 VPS 18738
ssh -L 127.0.0.1:18738:127.0.0.1:18738 <user>@<VPS> -N -f

# VPS 到 VM：Web 反向隧道，只绑 VPS 本地
ssh -R 127.0.0.1:18737:127.0.0.1:18737 <user>@<VPS> -N -f
ssh -R 127.0.0.1:18736:127.0.0.1:18736 <user>@<VPS> -N -f
```

隧道保活先查现有的保活任务和 systemd unit，不要重复建。新增保活前确认探针测的是真监听和 ready 帧，不只是进程在。本地健康而公网 502 时先按隧道滞后处理，等几分钟复测，不要重拉本地服务。

## 4. nginx 配置

```nginx
server {
    server_name <your-domain>;
    location / {
        proxy_pass http://127.0.0.1:18737;
        proxy_http_version 1.1;
        proxy_set_header Host $host;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection "upgrade";
    }
    location /ws {
        proxy_pass http://127.0.0.1:18736;
        proxy_http_version 1.1;
        proxy_set_header Host $host;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection "upgrade";
        proxy_read_timeout 3600s;
        proxy_send_timeout 3600s;
    }
    listen 443 ssl;
    # 证书路径以 certbot 实际签发的为准，改完先 nginx -t 再 reload
}
```

改 nginx 前先盘点现有站点配置并备份，改完 `nginx -t` 通过再 reload。不要为了避冲突直接删默认站点。

## 端口清单

| 端口 | 位置 | 用途 |
|------|------|------|
| 18736 | VM 127.0.0.1 | 感知 WebSocket |
| 18737 | VM 127.0.0.1 | Web UI HTTP |
| 18738 | VPS 127.0.0.1，VM 经隧道同号 | Gemini Live 桥接 |
| 18739 | VM | nanoMuse Web 控制台，可选 |

## 验证

逐腿验证，缺一腿不算通：本地 18736 和 18737 监听、隧道口 18738 监听、VPS 桥接 ready 帧、公网 HTTPS 200、浏览器 auth 通过、麦克风转写出现、指令进队列且 processed 有记录。

验证指令执行时用无害的白名单状态任务，并核对退出码。退出码非零就报失败，不要因为输出里有 200 字样就报一切正常。
