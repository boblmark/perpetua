# Phase 4: VPS 上 nginx + Let's Encrypt

## 1. 装软件
先确认服务器是 Debian 或 Ubuntu 且有 root 权限，非 apt 系换对应包管理器，脚本的日志路径也按实际权限改。
```bash
apt-get update -qq && DEBIAN_FRONTEND=noninteractive apt-get install -y -qq \
  nginx certbot python3-certbot-nginx
```

## 2. 写 nginx 站点配置
模板见 `references/nginx-site.conf.example`。把示例域名和后端端口换成已确认的值。写之前盘点现有站点并备份将修改的配置。
关键点：
- 80 端口先只做反代（certbot 稍后会加上 443 和跳转）。
- 每个 server 块里必须给 `/.well-known/acme-challenge/` 开例外（否则挑战请求会被 proxy_pass 吃掉）：
  ```nginx
  location ^~ /.well-known/acme-challenge/ {
      default_type "text/plain";
      root /var/www/html;
  }
  ```
- `nginx -t` 通过后才 reload。不要删除默认站点或已有站点来绕过冲突，先查清哪个站点占用了相同 `server_name` 或端口。

## 3. 等 DNS 生效后申请证书
不要在会话里轮询等，把已改好占位值的 `bin/setup_https.sh` 传到服务器后台运行，并保留日志供复查：
```bash
setsid nohup /root/setup_https.sh >/dev/null 2>&1 < /dev/null &
```
脚本每约 100 秒查一次公网 DNS，全部主机名都解析到服务器 IP 后自动跑：
```bash
certbot --nginx -d example.com -d www.example.com \
  --non-interactive --agree-tos -m user@example.com --redirect
```

## 4. 验证
```bash
curl -s -o /dev/null -w "%{http_code}\n" https://example.com/
curl -s -o /dev/null -w "%{http_code}\n" https://www.example.com/
```
证书续期不要假设已配好，检查 certbot 的 systemd timer 或 cron 是否存在且启用，没有就补上并验证一次。后台脚本的退出状态看不到，轮询 `/root/setup_https.log` 到 DONE 或失败行再报告结果，超时未出结果就报告仍在等待，不要默认成功。

## SSH 连通性
先确认能 SSH 到目标服务器再操作。路由和代理读当前环境配置，不要把某次环境的代理地址写死进命令。连不上先解决网络再继续。
