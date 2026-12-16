# Aliyun 域名、DNS 与 HTTPS

## 先确认范围

- 向用户确认域名、目标服务器、需要的子域名、每个子域名指向的后端端口和证书通知邮箱，缺一项就先问清再动手。

- 把首年价、续费价、注册年限和附加项逐项报给用户，得到对这个域名和这个总价的明确批准后再提交订单。

- 让用户亲自完成扫码登录、实名信息填写、证件上传和付款，不要在聊天、文件或记忆里索要、保存或转述身份证号和证件照片。

- 在订单页停在付款之前，把订单号、金额和用户自己的付款入口交给用户，等用户确认付款成功后再继续。

## 注册域名

- 按 [references/order-flow.md](references/order-flow.md) 用 `browser.browse` 查可注册状态并走到订单确认，携带已批准的域名和年限，核对页面总价与批准金额一致。

- 取消建站、邮箱、云服务器等未批准的附加项，总价或年限与批准不一致时停下重新确认。

- 遇到实名信息模板时把浏览器交给用户填写和上传证件，用户完成后再继续，不要代填证件信息。

- 付款后在控制台核对域名状态、持有者和到期日，再进入 DNS 阶段，不要只凭付款成功页判断注册完成。

- 下单和配 DNS 用同一个阿里云账号时顺序执行，不要并行跑两个写入任务。

## 配置 DNS

- 按 [references/dns.md](references/dns.md) 先读现有解析记录，列出将新增、修改或删除的每条记录，确认不会覆盖正在使用的记录后再写入。

- 只添加用户批准的主机记录，A 记录指向已确认的服务器地址，TTL 设 10 分钟方便纠错。

- 用公共 DNS 查询逐条验证每个主机名返回目标地址，控制台显示已添加不等于公网已生效。

- 新注册域名出现 NS 同步延迟时等待并复查，不要反复删除重建记录，也不要在公网未生效时申请证书。

## 配置 nginx 与证书

- 先确认到目标服务器的 SSH 路由和登录方式，路由读当前环境配置，不要把某次环境的代理地址写死进脚本或命令。

- 按 [references/https-setup.md](references/https-setup.md) 先盘点现有 nginx 站点、监听端口和证书，备份将修改的配置，并确认新站点不会抢占已有域名。

- 写配置后先跑 `nginx -t`，通过后才 reload，失败时恢复备份并报告，不要删除默认站点或已有站点来绕过冲突。

- 等每个主机名的公网解析都返回目标地址后再跑 certbot，证书域名集合必须与 nginx 的 `server_name` 和已生效的 DNS 三者一致。

- 用 `bin/setup_https.sh` 等待 DNS 时先把占位域名、地址和邮箱换成已确认的值，脚本拒绝占位值运行，certbot 或 HTTPS 验证失败时以非零状态退出并保留日志。

- 逐个请求每个 HTTPS 地址并记录状态码，再检查证书覆盖的域名和到期日，全部通过才报告完成。

## 报告结果

- 报告域名状态、到期日、实际添加的 DNS 记录、每个 HTTPS 地址的验证结果和证书到期日。

- 把仍待用户完成的付款、实名或登录步骤单独列明，并说明卡在哪一步，不要把待用户操作报告成失败或完成。

## References

- 打开 [references/order-flow.md](references/order-flow.md) 处理万网查域名、下单和实名模板阶段。

- 打开 [references/dns.md](references/dns.md) 添加和验证 A 记录。

- 打开 [references/https-setup.md](references/https-setup.md) 在服务器上配置 nginx 和证书。

- 参考 [references/nginx-site.conf.example](references/nginx-site.conf.example) 写反代站点，替换其中的示例域名和后端端口。

- 用 `muse.read` 打开 `bin/setup_https.sh` 查看等待 DNS 和申请证书的脚本，替换占位值后再传到目标服务器。

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Websites

- [阿里云万网](https://wanwang.aliyun.com/) 用于查域名和下单。把已批准的域名和年限带入 `browser.browse`，核对首年价、续费价、附加项和订单总价。

- [阿里云 DNS 控制台](https://dns.console.aliyun.com/) 用于管理解析记录。把已批准的主机记录清单带入 `browser.browse`，写入前先读现有记录，写入后逐条核对。

## Alternatives for better results

- 域名已在别处注册时跳过购买阶段，只做 DNS 和 HTTPS，不要为了套流程转移注册商。

- 子域名很多或需要通配证书时先比较 DNS 验证方式的证书申请，不要逐个主机名硬凑 HTTP 验证。

- 后端不在同一台服务器时先确认反代目标和防火墙，再写 nginx，不要默认后端在本机端口。
