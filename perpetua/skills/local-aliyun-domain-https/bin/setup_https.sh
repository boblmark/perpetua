#!/bin/bash
# 用法：先改下面的 DOMAIN / SERVER_IP / EMAIL / HOSTS，再传到目标服务器运行：
#   setsid nohup /root/setup_https.sh >/dev/null 2>&1 < /dev/null &
# 等公网 DNS 生效后自动用 certbot --nginx 申请证书并验证。
# 占位值未替换时拒绝运行。certbot 或验证失败时以非零状态退出。
DOMAIN="example.com"
SERVER_IP="192.0.2.1"
EMAIL="user@example.com"
HOSTS=("example.com" "www.example.com")  # 与 nginx server_name 对应
BACKEND_CHECK_URLS=("https://example.com/" "https://www.example.com/")

LOG=/root/setup_https.log
exec >>"$LOG" 2>&1

case "$DOMAIN $SERVER_IP $EMAIL ${HOSTS[*]} ${BACKEND_CHECK_URLS[*]}" in
  *example.com*|*192.0.2.1*)
    echo "[$(date)] 占位值未替换，拒绝运行"
    exit 2
    ;;
esac

echo "[$(date)] 开始等待 DNS 生效: ${HOSTS[*]} -> $SERVER_IP"
for i in $(seq 1 72); do  # 最多约 2 小时
  ok=1
  for h in "${HOSTS[@]}"; do
    answers=$(dig +short "$h" A @8.8.8.8 2>/dev/null)
    echo "[$(date)] try $i: $h=$(echo "$answers" | tr '\n' ' ')"
    echo "$answers" | grep -Fqx "$SERVER_IP" || ok=0
  done
  if [ "$ok" = 1 ]; then
    echo "[$(date)] DNS 已生效，申请证书..."
    args=()
    for h in "${HOSTS[@]}"; do args+=(-d "$h"); done
    if ! certbot --nginx "${args[@]}" \
      --non-interactive --agree-tos -m "$EMAIL" --redirect; then
      echo "[$(date)] certbot 失败"
      exit 1
    fi
    sleep 3
    echo "--- verify ---"
    verify_ok=1
    for u in "${BACKEND_CHECK_URLS[@]}"; do
      code=$(curl -s -o /dev/null -w "%{http_code}" "$u" --max-time 15)
      echo "$u -> $code"
      case "$code" in 2*|3*) ;; *) verify_ok=0 ;; esac
    done
    if [ "$verify_ok" != 1 ]; then
      echo "[$(date)] HTTPS 验证未通过"
      exit 1
    fi
    echo "[$(date)] DONE"
    exit 0
  fi
  sleep 100
done
echo "[$(date)] 超时：DNS 2小时未生效，退出"
exit 1
