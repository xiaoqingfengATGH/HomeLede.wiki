HomeTunnel 是 HomeLede 基于 Cloudflare Tunnel 提供的内网穿透方案，可以把家中 NAS、下载机、智能家居网关等内网服务发布到你自己的域名，无需公网 IP，也无需开放路由器入站端口。

### 它能做什么

- **0 费用**：只用到 Cloudflare 免费套餐能力（Tunnel、Workers、DNS）。域名几乎是每位开放服务用户都已经拥有的基础设施，因此域名费用不应计入 HomeTunnel 的使用成本。
- **无需公网 IP / DDNS**：路由器主动与 Cloudflare 建立出站连接，NAT 后的家庭宽带、IPv6-only 线路都能直接用；每个服务都有自己的固定子域名，家庭 IP 变化无感知。
- **自动 HTTPS**：公网流量默认走 HTTPS，Cloudflare 自动签发并续期证书。
- **可远程启停，降低暴露风险**：隧道默认关闭，只有在你需要时才从外网打开，用完即关；即使忘记关闭，也会在约定时间或本地硬上限到达后自动熄灭，避免内网服务长期暴露在公网。

### 与 FRPS / IPv6 方案对比

| 对比维度 | HomeTunnel | FRPS / IPv6 方案 |
|---|---|---|
| 公网 IP | 不需要 | FRPS 需要公网服务器；IPv6 需要全链路公网 IPv6 |
| 额外服务器 | 不需要，Cloudflare 边缘即入口 | FRPS 需租用 VPS（付费且需运维） |
| HTTPS 证书 | 边缘终结，自动签发续期 | FRPS 常为明文或自签；IPv6 需每个服务单独配证书 |
| 地址稳定性 | 自有域名下固定主机名 | FRPS 依赖固定 IP；IPv6 前缀变化仍需 DDNS6 |
| 防火墙 / 运营商 | 纯出站连接，无需开放入站端口 | FRPS 服务器需开端口；IPv6 常被拦截或移动网不可用 |
| 成本 | 免费 | FRPS 需 VPS 租金；IPv6 免费但受限 |

### 使用前提

1. 一个 Cloudflare 账号（免费注册即可）。
2. 一个 DNS 托管到 Cloudflare 的域名（域名注册商不限）。
3. 一台刷有 HomeLede 固件并已安装 HomeTunnel 应用的路由器。

### 菜单位置

登录 LuCI → 顶部菜单“服务” → “HomeTunnel”。

页面共六个标签：

- **状态**：查看隧道运行状态、保存 ON/OFF 开关书签。
- **拓扑**：图形化展示当前配置的数据流。
- **接入**：首次配置向导，完成 Cloudflare 授权、隧道创建、开关服务部署。
- **接入规则**：添加要开放到公网的内网服务。
- **设置**：修改隧道名称、域名、运行模式、TTL、自动续期等参数。
- **使用说明**：在固件内查看使用方法与安全提示。

### 第一步：完成接入向导

打开“服务 → HomeTunnel → 接入”，按向导完成六步。下面按一次完整绑定的顺序，将 **HomeTunnel 固件端** 与 **Cloudflare 网页端** 的操作对应起来。

> **截图阅读说明**：截图中的域名、子域名和内网地址仅为演示，请替换成你自己的配置。授权链接中的临时参数、设备授权码、账户邮箱以及开关链接中的密钥已在文档图片中遮盖；操作时请使用你当前页面生成的信息，不要照抄截图。两次 Cloudflare 授权用途不同：第①步用于创建 Tunnel，第④步用于部署控制隧道启停的 Worker。

#### ① Cloudflare 授权：允许创建 Tunnel

**HomeTunnel 固件端**：点击“开始授权”，页面会给出一个以 `https://dash.cloudflare.com/argotunnel` 开头的链接。打开这个链接，进入 Cloudflare 授权页面。

![HomeTunnel：开始 Cloudflare 授权并生成授权链接](https://raw.githubusercontent.com/wiki/xiaoqingfengATGH/HomeLede/assets/hometunnel/Step01.png)

**Cloudflare 网页端**：登录自己的账号，在列表中选择一个域名（不必是最终要使用的域名）。

![Cloudflare：选择用于 Tunnel 授权的域名](https://raw.githubusercontent.com/wiki/xiaoqingfengATGH/HomeLede/assets/hometunnel/Step01-Sub1.png)

核对授权对象，点击“授权”。

![Cloudflare：确认并授权 Tunnel](https://raw.githubusercontent.com/wiki/xiaoqingfengATGH/HomeLede/assets/hometunnel/Step01-Sub2.png)

看到成功提示后，关闭该窗口，返回 HomeTunnel 向导。向导会自动继续到下一步。

![Cloudflare：Tunnel 授权成功](https://raw.githubusercontent.com/wiki/xiaoqingfengATGH/HomeLede/assets/hometunnel/Step01-Sub3.png)

> 如果授权链接长时间未出现，检查路由器 DNS 解析是否正常，刷新页面重试。

#### ② 创建隧道：命名并保存凭据

**HomeTunnel 固件端**：给隧道起一个名字（默认 `hometunnel`），点击“创建隧道”。系统会在 Cloudflare 侧创建一条 Tunnel，并把凭据保存在路由器本地。

![HomeTunnel：填写隧道名称并创建隧道](https://raw.githubusercontent.com/wiki/xiaoqingfengATGH/HomeLede/assets/hometunnel/Step02.png)

#### ③ 选择域名：确定公网服务使用的域名

**HomeTunnel 固件端**：点击“获取域名列表”，获取 Cloudflare 账号下的域名。

![HomeTunnel：获取 Cloudflare 域名列表](https://raw.githubusercontent.com/wiki/xiaoqingfengATGH/HomeLede/assets/hometunnel/Step03.png)

从下拉框选择最终用于开放服务的域名，确认其状态为“可用”，点击“使用域名”。需要重新查询时，可点击“刷新列表”。

![HomeTunnel：选择可用域名并确认使用](https://raw.githubusercontent.com/wiki/xiaoqingfengATGH/HomeLede/assets/hometunnel/Step03-Sub2.png)

> 只有状态为“可用”的域名才能被选择。如果域名刚添加到 Cloudflare 但 NS 还没切换，会显示“未完全生效”。

#### ④ 授权开关服务：完成 Cloudflare 设备授权

开关服务是一个部署在你自己 Cloudflare 账号下的 Worker，用于从外网控制隧道启停。这一步的授权与第①步的 Tunnel 授权不同，需要单独完成。

**HomeTunnel 固件端**：点击“开始授权”。

![HomeTunnel：开始授权开关服务](https://raw.githubusercontent.com/wiki/xiaoqingfengATGH/HomeLede/assets/hometunnel/Step04.png)

页面生成授权链接和授权码后，打开链接。保持向导页面打开，稍后还要返回这里。

![HomeTunnel：生成设备授权链接与授权码](https://raw.githubusercontent.com/wiki/xiaoqingfengATGH/HomeLede/assets/hometunnel/Step04-sub1.png)

**Cloudflare 网页端**：在“Authorize your device”页面，确认显示的代码与你当前 HomeTunnel 页面中的授权码一致，再点击 **Continue**。仅在你本人发起这次授权时继续；如果代码过期，请回到向导重新发起授权。

![Cloudflare：核对设备授权码并点击 Continue](https://raw.githubusercontent.com/wiki/xiaoqingfengATGH/HomeLede/assets/hometunnel/Step04-sub2.png)

在“Wrangler wants to access your account”页面核对账号与权限，点击 **Authorize**。

![Cloudflare：检查账号与权限并点击 Authorize](https://raw.githubusercontent.com/wiki/xiaoqingfengATGH/HomeLede/assets/hometunnel/Step04-sub3.png)

看到“Authorization granted to Wrangler”后，即已完成这次授权。关闭窗口并返回 HomeTunnel，页面会自动继续。

![Cloudflare：Wrangler 授权成功并返回向导](https://raw.githubusercontent.com/wiki/xiaoqingfengATGH/HomeLede/assets/hometunnel/Step04-sub4.png)

> 该页面显示的“Wrangler”是 Cloudflare 官方 CLI 的标识，属正常现象。无需为了完成此向导在电脑上另外安装 Wrangler，也无需操作成功页中的 AI 工具推荐。

#### ⑤ 部署开关服务：设置控制子域名

**HomeTunnel 固件端**：输入开关服务使用的子域名，完整域名会实时显示。默认前缀为 `ctl`，即 `ctl.<你的域名>`；你也可以换成自己的前缀。

![HomeTunnel：设置开关服务子域名](https://raw.githubusercontent.com/wiki/xiaoqingfengATGH/HomeLede/assets/hometunnel/Step05.png)

点击“立即部署”，等待日志显示 Worker 上传成功、自定义域名绑定成功。截图中的示例将前缀改成了 `homectl`，后面的开关访问也使用这个前缀。

![HomeTunnel：Worker 上传与自定义域名绑定成功](https://raw.githubusercontent.com/wiki/xiaoqingfengATGH/HomeLede/assets/hometunnel/Step05-sub01.png)

如果该子域名已被其他 Worker 或 DNS 记录占用，向导会提示你换一个子域名，或确认接管。不要接管仍在使用的其他服务。

#### ⑥ 验证完成：结束绑定向导

**HomeTunnel 固件端**：点击“验证”，系统会检查 Cloudflare 授权、隧道、Worker、DNS 记录是否全部就位。通过后隧道开关控制进程启动，并自动跳转到状态页。

![HomeTunnel：验证配置并完成接入向导](https://raw.githubusercontent.com/wiki/xiaoqingfengATGH/HomeLede/assets/hometunnel/Step06.png)

> 默认运行模式为“按需启停”。完成绑定并不意味着内网服务已经持续对外开放；还要配置接入规则，并在需要访问时开启隧道。

> 向导完成后，“接入”页会进入锁定状态。若要更换域名，需要先点击“取消授权”，这会删除 Cloudflare 侧的隧道、DNS 记录和 Worker，但保留本地接入规则。

### 第二步：添加接入规则

进入“服务 → HomeTunnel → 接入规则”，点击“添加”。

| 字段 | 说明 |
|---|---|
| 名称 | 规则备注，如 `NAS`、`Aria2` |
| 子域名 | 公网访问用的前缀，如 `nas`，最终地址为 `https://nas.<你的域名>` |
| 服务地址 | 内网服务地址，如 `http://192.168.1.10:5000`、`http://192.168.1.1:8080` |
| 路径正则 | 可选，只转发匹配路径 |
| 回源 Host 头 | 可选，源站在域名反代后面时需要 |
| 跳过 TLS 校验 | 对 https 源站使用自签名证书时勾选 |
| 连接超时 | 源站连接超时秒数 |

填写后保存并应用，DNS 记录会自动发布到 Cloudflare。

#### 规则示例：将一个内网 HTTPS 服务映射到子域名

截图中添加了一条名为 `VMHost` 的规则：子域名为 `vmhost`，服务地址为 `https://192.168.1.254`。由于示例源站使用自签名证书，勾选了“跳过 TLS 校验”。如果你的源站证书可以正常校验，则无需勾选。

![HomeTunnel：填写接入规则并保存应用](https://raw.githubusercontent.com/wiki/xiaoqingfengATGH/HomeLede/assets/hometunnel/Step07.png)

> 图中使用管理服务演示字段对应关系，不代表建议将 ESXi 等管理入口直接开放到公网。实际使用应优先选择有完善身份认证的业务服务；确需开放管理入口时，应增加访问控制。

#### 拓扑核对：区分控制链路与访问链路

进入“拓扑”，可以核对两条链路：上半部分是“开关书签 → Cloudflare Worker → 路由器开关控制进程”；下半部分是“外网浏览器 → Cloudflare 边缘 → 隧道 → 内网服务”。

![HomeTunnel：核对开关控制链路与内网服务访问链路](https://raw.githubusercontent.com/wiki/xiaoqingfengATGH/HomeLede/assets/hometunnel/Step07-sub01.png)

截图此时显示 **OFF / 隧道未开启**，这是按需模式下尚未打开隧道的状态，并不表示接入规则配置失败。拓扑页下方也可以复制“开”和“关”的书签链接。

> **安全提示**：不建议把路由器管理界面、打印机维护页面等安全防护薄弱的服务开放到公网。NAS、下载机等服务也应设置强密码、开启密码穷举阻断、及时查看日志。

### 第三步：远程开启与关闭隧道

向导完成后，进入“服务 → HomeTunnel → 状态”页。

页面会显示：

- 隧道当前开关状态
- 本次开启剩余时间
- Cloudflare 侧开关服务状态
- ON / OFF 两个书签链接及二维码

把 ON / OFF 链接保存为浏览器书签，或发到自己的手机。需要访问家中服务时，在外网设备打开 ON 链接，发出开启指令（默认 45 分钟，有流量时自动续期）；用完打开 OFF 链接关闭。

#### ① 打开 ON 书签，确认开关响应

截图中浏览器打开了开关服务的 `/on` 链接，返回 JSON。`state` 为 `on` 表示开关已设为开启，`valid_minutes` 为本次有效分钟数，`expires_at` 为到期时间。

![开关服务：ON 链接返回开启状态和有效时间](https://raw.githubusercontent.com/wiki/xiaoqingfengATGH/HomeLede/assets/hometunnel/Step08.png)

> ON/OFF 链接包含控制密钥，持有链接的人可以控制你的隧道启停。请像密码一样保管，不要发布完整链接、二维码或未脱敏的截图。文档图片已遮盖密钥。

#### ② 回到状态页，等待本地隧道启动

在“状态”页查看 Cloudflare 侧开关、本地隧道进程、开关控制进程等信息，也可以使用页面上的“开启隧道”和“关闭隧道”按钮。

![HomeTunnel：检查开关状态、剩余时间与本地进程](https://raw.githubusercontent.com/wiki/xiaoqingfengATGH/HomeLede/assets/hometunnel/Step08-sub1.png)

**注意这张截图中的状态差异**：Cloudflare 侧开关已显示“开启”、剩余 44 分钟，但本地“内网穿透隧道进程”仍显示“已停止”。它只表明开关指令已经生效，不能单凭这一张图判断本地隧道已经启动。先等待一个轮询周期并刷新；如果仍未运行，请按下方常见问题检查。开关响应成功与内网服务真正可访问是两项不同的验证。

#### ③ 从外网访问接入规则中的公网入口

等隧道进程运行后，在外网浏览器打开接入规则对应的公网域名。最后一张截图显示，通过 `vmhost` 子域名打开了 VMware ESXi 登录页，对应前面配置的内网 HTTPS 服务。

![访问验证：通过公网子域名打开内网服务登录页](https://raw.githubusercontent.com/wiki/xiaoqingfengATGH/HomeLede/assets/hometunnel/Step08-sub2.png)

这张图展示了目标服务登录页已经打开，但不代表绕过了服务本身的认证。实际验收时，建议用手机移动数据等外网环境测试，并在用完后打开 OFF 书签，确认隧道关闭。

即使忘记关闭，隧道也会在到达最大 TTL 或本地硬熔断时间后自动熄灭，避免内网长期暴露。

### 运行模式说明

进入“服务 → HomeTunnel → 设置”可以切换模式：

- **按需启停（推荐）**：隧道默认关闭，通过 ON/OFF 链接远程控制。
- **始终开启**：开机即连接，适合需要 7×24 对外提供服务的场景；除非你对网络安全防护有充足经验，否则不建议使用。

按需模式下可调整：

- **默认 TTL**：每次 ON 后隧道保持开启的时长。
- **最大 TTL**：单次开启的最长时长上限。
- **自动续期**：检测到真实流量时自动延长 TTL。
- **硬熔断**：本地强制关闭时间，用于防止忘记关隧道或开关服务不可达时长期暴露。

### 连接缓慢或断流：尝试切换边缘协议

“边缘协议”控制的是 **路由器上的 cloudflared 与 Cloudflare 边缘节点之间的连接**，不是浏览器访问公网域名的协议，也不是接入规则中的内网 HTTP/HTTPS 服务协议。

HomeTunnel 默认选择 `auto`：cloudflared 优先使用基于 UDP 的 **QUIC（UDP 7844）**，无法建立 UDP 连接时会回退到基于 TCP 的 **HTTP/2（TCP 7844）**。但 UDP 能连接不代表连接质量良好，不能依赖自动回退来解决所有丢包、限速或间歇性断流问题。

在中国境内部分运营商线路中，UDP 流量可能受到 QoS、限速或丢包等因素影响。移动、电信部分线路的实测曾出现隧道响应缓慢、断流的现象；如果内网服务本身访问正常，而隧道访问不稳定，可以尝试将边缘协议改为 `http2`，再比较切换前后的响应速度与稳定性。**改善程度取决于具体地区、线路和时段，不能仅凭运营商名称判断，也不能把所有连接故障都归因于 UDP QoS。**

#### 如何设置与生效

1. **按需启停模式**：先使用 OFF 书签或“状态”页的“关闭隧道”按钮关闭隧道，等待状态页确认 Cloudflare 侧开关为关闭、本地内网穿透隧道进程已停止。不要只手动停止本地进程，否则远端开关仍为 ON 时，开关控制进程可能再次拉起隧道。**无需停止开关控制进程，也无需取消勾选“启用”。**
2. 进入 **服务 → HomeTunnel → 设置**，找到 **边缘协议**，将 `auto` 或 `quic` 改为 **`http2`**，点击 **保存并应用**。
3. 等待应用完成，回到“状态”页确认仍处于关闭状态，再使用 ON 书签或“开启隧道”按钮开启。新启动的 cloudflared 会读取保存后的协议设置。
4. 从外网访问已配置的服务，比较响应速度与连接稳定性；需要核对实际连接协议时，可在路由器系统日志中查看 cloudflared 成功注册连接时的 `protocol=http2` 信息。

![HomeTunnel：在设置中将边缘协议切换为 http2，并保存应用](https://raw.githubusercontent.com/wiki/xiaoqingfengATGH/HomeLede/assets/hometunnel/HOMELEDE-设置-LuCI-10-10-2026_11_59_PM.png)

> **生效与中断提示**：协议是 cloudflared 启动参数，不能在现有连接上无缝热切换。先关闭再修改是避免打断正在使用的会话的推荐流程，并非界面只允许关闭时修改。当前服务的 reload 会执行 stop/start，保存并应用可能触发数据面短暂启动，应以应用后的实际状态为准；不要把 OFF 理解成配置应用期间绝不会启动进程的保证。“始终开启”模式不受远端 ON/OFF 控制，保存并应用会重启隧道，应在可接受连接中断时操作。仅点击“保存”不能视为运行中的隧道已经切换协议。

> **免费服务的可用性边界**：HomeTunnel 使用的 Cloudflare 免费套餐不提供 SLA（服务等级协议）或持续可用性保证，仍可能出现不可预期的中断。切换 HTTP/2 可以帮助规避部分 UDP 链路问题，但不能解决 Cloudflare 服务侧故障、维护或其他上游网络问题；这类中断不是调整 HomeLede 侧连接参数就能保证消除的。不要将免费隧道视为有可用性承诺的关键业务专线。

参考：[Cloudflare 协议参数说明](https://developers.cloudflare.com/cloudflare-one/networks/connectors/cloudflare-tunnel/configure-tunnels/run-parameters/#protocol)、[隧道连接端口说明](https://developers.cloudflare.com/cloudflare-one/networks/connectors/cloudflare-tunnel/configure-tunnels/tunnel-with-firewall/)、[Cloudflare Access 套餐与可用性说明](https://www.cloudflare.com/zero-trust/products/access/)。

### 常见问题

**向导卡住或授权失败**

- 确认路由器能正常访问 `cloudflare.com` 和 `dash.cloudflare.com`。
- 确认域名已在 Cloudflare 完成 NS 切换并处于“可用”状态。
- 重新进入“接入”页，按提示重新授权。

**ON 链接打开后仍无法访问内网服务**

- 等待 10–20 秒，让路由器拉取开关指令并启动 cloudflared。
- 检查“状态”页的隧道进程是否显示“运行中”。
- 检查“接入规则”中的服务地址和端口是否正确，且该服务在内网可访问。

**想换域名怎么办**

- 进入“接入”页，点击“取消授权”，按提示删除 Cloudflare 侧资源。
- 取消授权后本地接入规则会保留，重新走一遍向导选择新域名即可。

**与 PassWall2 等代理共存**

- cloudflared 与 Cloudflare 边缘默认走 QUIC（UDP 7844），若被路由器自身代理策略劫持，可在“设置”中把边缘协议切换为 `http2`。
- 开关服务必须使用自定义域名，`workers.dev` 默认域名在某些网络下可能被阻断。
