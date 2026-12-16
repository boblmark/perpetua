# Phase 3: DNS 解析（browser 任务）

## 添加 A 记录
- 打开 `https://dns.console.aliyun.com/`，确认是持有该域名的同一阿里云账号。
- 先读现有记录，确认目标主机名没有正在使用的记录会被覆盖，再逐条添加：
  - 主机记录：按用户批准的 hosts 列表，例如 `@` / `www`
  - 记录类型：A，线路：默认，记录值：服务器 IP，TTL：10 分钟
- 加完在记录列表页逐条核对主机名、类型和记录值。

## 验证
```bash
DOMAIN="example.com"
for h in @ www; do
  d="$DOMAIN"; [ "$h" != "@" ] && d="$h.$DOMAIN"
  echo -n "$d: "; dig +short "$d" A @8.8.8.8
done
```

## 已知延迟
- 新注册域名可能出现 NS 同步延迟：控制台显示已添加，但权威 DNS 和公网 DNS 都查不到。
- 属正常，等即可（通常 10 分钟–数小时）。Phase 4 的 certbot 必须等公网 DNS 生效后再跑。
