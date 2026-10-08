HomeVPN 是 HomeLede 定制的 strongSwan IKEv2 + EAP-MSCHAPv2 VPN 服务器，iOS、Android、Windows、macOS 均可用系统内置或官方 App 直接连接。适合拥有公网 IP（IPv4 或 IPv6）的用户，把移动设备安全地接回家中局域网。

### 与 HomeTunnel 的区别

| 场景 | 推荐方案 |
|---|---|
| 没有公网 IP / 不想开放端口 | HomeTunnel（Cloudflare Tunnel） |
| 有公网 IPv4 或 IPv6，需要完整 VPN 接入 | HomeVPN |

HomeVPN 是一条真正的 VPN 隧道，连接后你的设备就像直接在家里的局域网中一样，可以访问 NAS、打印机、智能家居管理地址，也可以把全部流量迂回家里再出去（全隧道模式）。

### 前置条件

1. **公网可达的地址**：IPv4 公网 IP、IPv6 公网地址，或 DDNS 域名指向该地址。
2. **端口可达**：UDP 500、UDP 4500，以及 ESP 协议需要从互联网可达到运行 HomeVPN 的路由器。
3. **证书**：
   - **ACME（推荐）**：在“服务 → Let's Encrypt”中用 DNS-01 申请好域名证书，然后在 HomeVPN 中选择 ACME 模式。iPhone/iPad 兼容性最好，申请时请选择 RSA 密钥长度。
   - **自签名**：HomeVPN 自动生成 CA 和服务器证书，但客户端需要手动信任 CA。
   - **导入**：上传自己的 PEM 格式服务器证书、私钥和 CA。

> HomeVPN 的服务器地址必须是一个域名或 IPv4 地址，且必须与证书中的某个 SAN 完全一致，不支持通配符证书。

### 菜单位置

登录 LuCI → 顶部菜单“VPN” → “HomeVPN”。

页面分为几个区域：

- **HomeVPN service**：总开关。
- **Server status**：服务、证书、防火墙规则、连接客户端状态。
- **Client IP allocation**：VPN 客户端获取 IP 的方式。
- **Server settings**：服务器地址、证书模式、ACME/自签名/导入配置。
- **EAP accounts**：添加/删除用户、下载客户端配置、设置固定 IP。
- **Manual client setup**：手动下载 CA、手动配置 IKEv2。

### 主路由部署

HomeLede 作为主路由时，配置最简单，所有功能都能直接使用。

#### 1. 设置服务器地址与证书

进入“Server settings”：

- **Server address (DDNS/IP)**：填写你从外网拨入使用的域名，例如 `vpn.example.com`。
- **Certificate mode**：
  - 选择“ACME / Let's Encrypt”，然后填写“ACME domain”，点击“Check again”确认本地证书可用。
  - 或选择“Self-signed (auto-generated)”直接自签名。
  - 有现成证书时选择“Import own certificate”上传。

点击“Save and apply”。

#### 2. 选择客户端 IP 分配模式

主路由下三种模式都可用，推荐如下：

| 模式 | 说明 | 主路由推荐度 |
|---|---|---|
| **LAN subnet pool + ARP proxy** | 从局域网子网划出地址池，VPN 客户端获得与家中设备同网段 IP，通过 ARP 代理与局域网互通 | ⭐ 推荐 |
| **DHCP (local dnsmasq)** | VPN 客户端从本机 dnsmasq 拿真实 LAN 租约，支持 mDNS/AirPlay，可为每用户固定 IP | 可选，但需关闭防火墙流量卸载 |
| **Independent subnet** | VPN 客户端使用独立子网，与本机 LAN 子网不同，主路由时也能工作 | 可选，配置稍复杂 |

主路由用 **LAN subnet pool + ARP proxy** 最简单，VPN 客户端和家里设备在同一网段，双向互通无额外路由配置。

#### 3. 添加用户并下载配置

在“EAP accounts”中：

- 输入用户名、密码（或点击 Random 随机生成），点击 Add。
- 用户右侧会生成两个按钮：
  - **iOS/macOS profile**：下载 `.mobileconfig`，发到手机/电脑后安装。
  - **Android .sswan**：下载后用 strongSwan App 导入。

ACME 模式下通常无需安装 CA；自签名模式需要在客户端信任 CA。

#### 4. 开启服务

点击“Enable HomeVPN”，确认 Server status 中：

- strongSwan (charon) running
- Listening (500/4500) yes
- Certificate SAN matches server address
- Connection loaded in charon

全部通过后即可从外网连接。

### 旁路由部署

HomeLede 作为旁路由时，IP 分配和路由需要特别处理，否则会出现“VPN 连上但无法访问家中设备”或“单向不通”的问题。

#### 旁路由的核心限制

HomeVPN 服务运行在旁路由上，但旁路由通常不是家庭网络的默认网关，也不是主 DHCP 服务器。这带来三个限制：

1. **入站 IKEv2 流量必须先到达旁路由**
   - 如果主路由是家里唯一有公网 IP 的设备，需要在主路由上把 UDP 500、UDP 4500、ESP 协议转发到旁路由的内网 IP。
   - 如果是 IPv6，主路由/光猫需要放行到旁路由 WAN/ LAN 口的相应入站。

2. **VPN 客户端子网需要回程路由**
   - VPN 客户端获得一个属于旁路由管理的 IP（可能是 LAN 子网的一段，也可能是独立子网）。
   - 家中其他设备如果要回包给 VPN 客户端，必须知道“这个子网在旁路由上”。
   - 主路由若没有这条回程路由，流量会走默认网关出去，导致 VPN 客户端能访问家里设备，但家里设备/互联网返回的流量回不来。

3. **DHCP 模式在旁路由上通常不可用**
   - DHCP 模式要求本机 dnsmasq 是 LAN 的 DHCP 服务器。旁路由不负责 DHCP 时无法使用。
   - 即使旁路由开了 DHCP，也必须确保主路由的 DHCP 范围与本机不冲突。

#### 旁路由推荐模式

| 模式 | 旁路由可用性 | 说明 |
|---|---|---|
| **LAN subnet pool + ARP proxy** | ✅ 可用 | 从主路由分配的 LAN 子网中切出一段，旁路由用 ARP 代理响应；主路由 DHCP 范围需避开这段地址 |
| **DHCP (local dnsmasq)** | ⚠️ 通常不可用 | 旁路由一般不负责 LAN DHCP |
| **Independent subnet** | ✅ 可用 | 最干净，但需要主路由添加静态回程路由；主路由加不了时用 NAT masquerade 单向访问 |

旁路由最稳妥的做法是 **LAN subnet pool + ARP proxy**。

#### 旁路由配置步骤

**步骤 1：确认旁路由的 LAN IP 在家庭主网段中**

例如主路由是 `192.168.1.1`，旁路由 LAN IP 是 `192.168.1.2`，网关指向主路由 `192.168.1.1`。

**步骤 2：在主路由上转发 IKEv2 端口到旁路由**

在主路由（或光猫）上配置端口转发/虚拟服务器：

- UDP 500 → `192.168.1.2:500`
- UDP 4500 → `192.168.1.2:4500`
- ESP 协议 → `192.168.1.2`（部分主路由叫“协议转发”或 IPsec ALG/透传）

如果主路由开启了 IPsec/IKEv2 相关 ALG，确认不会把流量拦截到自己本机。

**步骤 3：在 HomeVPN 中选择 LAN subnet pool + ARP proxy**

- IP allocation mode 选择“LAN subnet pool + ARP proxy”。
- Pool start / Pool end 填写一段主路由 DHCP 范围之外的地址，例如：
  - Pool start: `192.168.1.200`
  - Pool end: `192.168.1.220`
- 确保主路由的 DHCP 分配范围不覆盖 `192.168.1.200` ~ `192.168.1.220`。

保存并应用。

> 旁路由模式下不要选 DHCP 模式，除非你已经把旁路由配置成 LAN 的主 DHCP 服务器，并停用了主路由 DHCP。

**步骤 4：添加用户、开启服务、下载配置**

与主路由相同。

**步骤 5：测试双向访问**

连接 VPN 后：

- 从手机 ping 家里 NAS（`192.168.1.x`）应通。
- 从家里电脑 ping 手机获得的 VPN IP（如 `192.168.1.201`）也应通。
- 如果只有单向通，检查主路由是否有到 VPN 地址池的回程路由。LAN subnet pool + ARP proxy 模式一般由旁路由自己代理 ARP，主路由通常无需额外静态路由；如果仍不通，检查主路由是否把回程流量又发到了默认网关而不是旁路由。

#### 旁路由使用 Independent subnet 模式

如果你希望 VPN 客户端使用一个完全独立的子网（例如 `10.100.1.0/24`），则必须处理回程路由：

- **主路由能加静态路由**：
  - 在主路由添加：`ip route add 10.100.1.0/24 via 192.168.1.2`
  - 这样 VPN 客户端与家中设备可双向互通，最干净。
- **主路由不能加静态路由**：
  - 在 HomeVPN 中开启“NAT masquerade (side-router compatibility)”。
  - VPN 客户端访问家中设备时，源地址会被转换成旁路由的 LAN IP，家中设备回包自然回到旁路由。
  - **限制**：家中设备无法主动访问 VPN 客户端，且看不到客户端真实 IP。

HomeVPN 的“Server status”页面在 subnet 模式下会显示“Get main-router static route command (side-router mode only)”，可复制对应命令到主路由执行（重启后需在主路由配永久静态路由）。

### 客户端流量范围

在“Client IP allocation”中可选择：

- **Home LAN only (split tunnel)**：只有访问家庭网络的流量走 VPN，其他流量仍走客户端本地网络。适合只需要回家访问内网的场景。
- **All IPv4 traffic (full tunnel)**：全部 IPv4 流量都走 VPN，经过家里再出去。适合需要借用家里分流/去广告/安全策略的场景。

> IPv6 不会经过 HomeVPN 隧道。客户端如果同时拥有 IPv6，访问 IPv6 目标时仍走本地 IPv6 网络。

### 用户固定 IP

在 DHCP 模式下，可在“EAP accounts”中为每个用户设置 Fixed IP，下次连接时该用户会拿到指定地址。固定 IP 必须在 LAN 子网内且不冲突。

LAN subnet / Independent subnet 模式下，“Fixed IP”列会显示“未生效——IP 分配模式不是 DHCP”，这是正常提示。

### 常见问题

**连接时提示“服务器证书不受信任”**

- 自签名模式：客户端没有安装/信任 CA。请下载 `.mobileconfig` 或 CA 证书安装并信任。
- ACME 模式：确认证书 SAN 与服务器地址完全一致，且证书未过期。

**Windows 无法连接，手机可以**

- Windows 对 IKEv2 证书要求更严格，必须使用域名作为服务器地址，且域名必须在证书 SAN 中。
- 确认服务器地址填写的是域名而不是 IP。

**连上 VPN 但访问不了家里设备**

- 主路由：检查是否开启了“Home LAN only”，且目标设备确实在家庭 LAN 网段。
- 旁路由：检查端口转发是否正确、IP 分配模式是否合适、主路由 DHCP 范围是否与 VPN 地址池冲突。

**连上 VPN 但无法访问互联网（全隧道模式）**

- 全隧道模式下，流量要经家里再出去。确认：
  - 主路由/旁路由开启了正确的 NAT/转发；
  - VPN 客户端子网有回程路由；
  - 家里网络本身能上外网。

**strongSwan 无法启动，提示“foreign conf.d files”**

- HomeVPN 需要独占 strongSwan。检查 `/etc/swanctl/conf.d/` 是否有其他应用遗留的配置文件，删除后重试。

**提示“DHCP 模式与防火墙流量卸载冲突”**

- 如果开了 DHCP 模式，需要在“网络 → 防火墙 → 常规设置”中关闭“软件/硬件流量卸载”，或改用 LAN subnet pool 模式。

### 安全建议

- 一机一账号：每个用户/设备单独一个 EAP 账户，方便撤销。
- 强密码：避免使用简单密码，EAP-MSCHAPv2 密码在服务器端以明文形式保存（root 600 权限）。
- 及时更新：ACME 证书到期前会自动续期；自签名 CA 有效期 10 年，留意到期提示。
- 不要随意把 `.mobileconfig` 或 `.sswan` 配置文件外传，它们包含服务器地址和信任 CA。
