#!/bin/bash
# Local-only status check for the Dash MCP server.
# The public endpoint and port live in the tunnel script, not here,
# and no token is read by this script.
echo "=== local MCP server ==="
curl -s --max-time 5 http://127.0.0.1:8734/health | head -c 60; echo
code=$(curl -s -o /dev/null -w '%{http_code}' --max-time 5 http://127.0.0.1:8734/)
echo "root status: $code (401 expected without a token)"
echo "=== tunnel process ==="
pgrep -f "tunnel[.]sh" >/dev/null && echo "OK: tunnel.sh running" || echo "FAIL: tunnel.sh not running"
