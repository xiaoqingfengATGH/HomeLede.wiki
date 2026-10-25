# 主路由篇：发布第一个家庭服务

[返回手册首页](https://github.com/xiaoqingfengATGH/HomeLede/wiki/HomePublish-家庭服务直连发布) · [下一篇：从路由](https://github.com/xiaoqingfengATGH/HomeLede/wiki/HomePublish-从路由与旁路由配置)

## 1. 场景：在外面访问家里的 NAS

假设 Homelede 是家庭主路由，NAS 已经能在家庭网络中正常访问。我们要让外部用户通过 `https://nas.example.com:8443` 访问 NAS，同时仍由 NAS 自己负责登录认证。

![光猫桥接，Homelede 拨号并作为主路由：IPv4 与 IPv6 访问链路](https://raw.githubusercontent.com/wiki/xiaoqingfengATGH/HomeLede/images/homepublish/topology/01-bridge-homelede.png)

光猫采用桥接模式，Homelede 负责宽带拨号并运行 HomePublish。外网通过 IPv6 访问 Homelede 公网 IPv6；通过 IPv4 访问则需要 Homelede 有真公网 IPv4。HomePublish 收到请求后，再转给家庭 NAS。

图中的 `8443` 是可配置入口的示例，不是固定要求。

这是 **HTTPS 反向代理**：浏览器与路由器之间加密，路由器与 NAS 之间按你选择的后端协议通信。本例中路由器到 NAS 这一段是 HTTP，不是全链路加密；如果希望后半段也加密，请使用后端 HTTPS 并验证其证书。

### 本篇统一示例

| 项目 | 示例值 | 你需要替换成 |
|---|---|---|
| 对外域名 | `nas.example.com` | 你自己管理、证书覆盖的完整域名 |
| 共享入口端口 | `8443` | 本机未占用、上游允许访问的端口 |
| NAS 后端地址 | `192.168.10.20` | 从 HomePublish 所在主机可以访问的地址 |
| NAS 后端端口 | `5000` | NAS 的实际业务端口 |
| 后端协议 | HTTP | 与后端真实服务一致的 HTTP 或 HTTPS |
| 入站区域 | 通常为 `wan` | 实际接收入站请求的区域 |

> 图中的实际域名与后端地址已遮盖；截图现有的服务名称与端口不是要求你采用的值。

## 2. 开始之前，检查四件事

### 2.1 NAS 在家庭网络内能正常访问

先在家中打开 NAS 的实际地址，确认页面能正常显示并登录。给 NAS 设置固定地址或 DHCP 静态租约，避免以后地址变化导致发布失效。

### 2.2 至少有一条可用的公网入站路径

- **真公网 IPv4**：外网可以通过该地址访问家庭入口，且运营商允许对应端口。若家里拿到的是运营商内网 IPv4 地址（大内网，CGNAT），蓝色入站路径不成立。如果只是光猫在拨号、Homelede 的 WAN 是光猫分配的内网地址，则先确认光猫有真公网 IPv4，再在光猫上配置转发。
- **公网 IPv6**：本机有可路由的公网 IPv6，且上游允许对应 TCP 入站；外部客户端也要能访问 IPv6。只有 `fe80::` 链路本地地址或 `fc00::/7` 内网地址，不满足公网发布条件。
- **同时使用 IPv4 和 IPv6（双栈）**：两种访问方式分别验证通过后，再同时发布 IPv4 域名记录（A）和 IPv6 域名记录（AAAA），不要因为选了“双栈”就认定两条公网路径都能访问。

> 如果光猫负责拨号，Homelede 的 WAN 获得的是光猫下发的私网 IPv4，即使 Homelede 是家中主要路由器，IPv4 配置仍要参考[从路由篇](https://github.com/xiaoqingfengATGH/HomeLede/wiki/HomePublish-从路由与旁路由配置)中的上游转发。

### 2.3 有自己的域名和正确的解析

`nas.example.com` 应解析到外部真正能到达的入口：

- A 记录：对应公网 IPv4。
- AAAA 记录：对应 HomePublish 所在主机可达的公网 IPv6。
- DNS 记录本身不填写 `8443` 之类的端口；端口写在访问 URL 中。

使用动态地址时，可以通过 ddns-go 自动检测地址并更新域名记录。地址来源配置正确时，IPv6 域名记录（AAAA）会指向 Homelede 公网 IPv6；IPv4 域名记录（A）会指向家庭入口的真公网 IPv4。

在大内网（CGNAT）下，ddns-go 也可能检测到运营商给多个用户共享的公网 IPv4。把域名指向它，仍不能用来直接访问家庭网络。

**DDNS 不会自动打通 NAT，也不会把私网地址变成公网地址。** 如果使用带代理能力的 DNS 平台，建议首次排障先用仅 DNS 解析，避免代理端口限制和协议支持差异混入问题；不要假设普通 HTTP 代理能转发原生 SSH 或任意 TCP。

### 2.4 ACME 中已有适用证书

在 **服务 → ACME 证书** 中申请或维护证书，再到 **HomePublish → 证书** 检查：

1. 证书状态和有效期正常。
2. “包含域名（SAN）”覆盖 `nas.example.com`。
3. 如果使用 `*.example.com`，它可以覆盖 `nas.example.com`，但不能覆盖根域 `example.com`，也不能覆盖 `a.nas.example.com`。
4. RSA 和 ECC 是不同证书项，选择实际可用的一项。

![证书列表：包含域名、有效期和使用情况](https://raw.githubusercontent.com/wiki/xiaoqingfengATGH/HomeLede/images/homepublish/screenshots/07-certificates.png)

*图 2：HomePublish 读取已有 ACME 证书，私钥不需要复制到浏览器。TLS 透传不使用这里的入口证书，见后文。*

## 3. 配置发布入口

打开 **HomePublish → 设置**。

![设置页：监听、默认证书、运行方式和放行端口预览](https://raw.githubusercontent.com/wiki/xiaoqingfengATGH/HomeLede/images/homepublish/screenshots/02-settings.png)

*图 3：实际设置页完整截图。截图设备使用 `lan` 入站；本篇主路由通常应选实际 WAN 所在的区域。*

### 3.1 地址族与监听方式

1. **地址族**：只发布 IPv4 就选 IPv4；只发布 IPv6 就选 IPv6；两者都准备好了再选“IPv4 / IPv6 双栈”。
2. **监听方式**：初次使用建议选“自动监听（推荐）”。
3. **共享入口端口**：选择一个运营商允许访问、且不与管理页面、其他代理或服务冲突的端口，本篇以 `8443` 为例。国内家庭宽带的 80、443 常见无法从外网访问；换成其他端口也要实测。当前界面接受 `1024–65535`，不要照搬只使用 `443` 的其他软件教程。

自动监听中的 `0.0.0.0` 和 `[::]` 表示相应地址族的**所有本机地址**，不是公网地址，也不是监听所有端口。不要把它们写进 DNS 或作为外部访问地址。

需要限定本机地址时，选择“指定本机地址（高级）”，按地址族选择真实网络和本机地址。动态地址变化后需要重新检查绑定；不要为方便而随意扩大监听范围。

### 3.2 入站区域

主路由一般选择 `wan`；IPv4、IPv6 应分别核对实际入站区域。不要把“后端 NAS 在 LAN”误当成“外部请求从 LAN 入站”。

本机放行规则只处理这台设备的防火墙。监听范围和入站放行也不是同一件事：自动监听会接收所有本机地址上的该端口，其他已经允许的区域仍可能访问到它。

### 3.3 默认证书与运行方式

- **HTTPS 默认证书**：选择覆盖 `nas.example.com` 的证书。后续服务默认可以继承它，也可以单独指定证书。
- **运行方式**：长期自用选“持续运行”；只想临时开放时选“限定时长”，再填写界面要求的时长。

第一次配置时先点 **仅保存**。这样可以先保存入口，再去配置服务，不因保存动作立即启动发布。若当前已经在运行，“仅保存”不会把新参数切换到正在使用的实例。

## 4. 添加 NAS 服务

打开 **HomePublish → 服务 → 添加**。编辑窗口分为三个页签。

![服务规则列表：编辑与添加入口](https://raw.githubusercontent.com/wiki/xiaoqingfengATGH/HomeLede/images/homepublish/screenshots/03-services.png)

*图 4：已有服务列表。这里的启用勾选属于服务规则，不是概览中的发布总开关。*

### 4.1 基本设置

- **启用**：勾选，让该规则参与发布。
- **名称**：填写容易识别的名称，例如“家庭 NAS”。
- **接入方式**：选择 **HTTPS 反向代理**。

![服务基本设置及各接入方式说明](https://raw.githubusercontent.com/wiki/xiaoqingfengATGH/HomeLede/images/homepublish/screenshots/04-service-basic.png)

*图 5：实机服务编辑窗口。截图展示现有服务，新增服务按本篇示例填写。*

### 4.2 接入设置：域名与证书

![接入设置：域名维护方式与证书继承](https://raw.githubusercontent.com/wiki/xiaoqingfengATGH/HomeLede/images/homepublish/screenshots/05-service-access.png)

可以选择以下两种 DNS 维护方式：

**方式 A：自行维护**

1. “DNS 维护方式”选“自行维护”。
2. “完整域名（精确匹配）”填 `nas.example.com`，不带 `https://`、端口或路径。
3. 自行在域名平台或既有 DDNS 工具里维护 A／AAAA。

**方式 B：本机 ddns-go 自动维护**

1. 先在本机 ddns-go 配好域名服务商账号并启用服务。
2. 在本页选择“本机 ddns-go 自动维护”和有权限管理该域名的账号。
3. 填主机名 `nas`、域名后缀 `example.com`，核对生成的完整域名；也可以直接填写完整域名。
4. 只勾选已具备公网路径的 A／AAAA 类型。界面“参考后缀”只是从已有 ddns-go 配置推导的参考，不是账号实际权限清单。

**自动维护什么时候开始？** “仅保存”只记录选择，不会把域名加入 ddns-go。显式启动或应用成功后，HomePublish 才尝试加入自动更新列表；之后还要检查结果提示、ddns-go 状态和实际 A／AAAA。若提示域名自动更新未完成，**发布服务仍可能已经运行**，不会因 DNS 设置失败而自动回滚关闭。不准备继续开放时，应明确停用发布，而不是只删除 DNS 记录。

**证书**：先选“继承入口默认证书”。如果该服务需要使用另一张证书，改选“独立指定”，然后选覆盖本域名的证书。

> 选择证书和配置域名匹配是两件事。通配证书覆盖多个名字，不意味着你填 `*.example.com` 就能建立一个通配服务规则；本页按完整域名精确匹配。

### 4.3 后端设置：请求交给谁

![后端设置：地址、端口、协议及 HTTPS 回源选项](https://raw.githubusercontent.com/wiki/xiaoqingfengATGH/HomeLede/images/homepublish/screenshots/06-service-backend.png)

本例填写：

| 字段 | 值 | 注意 |
|---|---|---|
| 后端地址 | `192.168.10.20` | 只填 IP 或主机名，不带协议、端口、路径；IPv6 在此填写裸地址 |
| 后端端口 | `5000` | 填 NAS 实际提供业务的端口 |
| 后端协议 | HTTP | 不要因为外部用 HTTPS，就把只有 HTTP 的后端误设为 HTTPS |
| 回源 Host | 先留空 | 默认使用外部访问域名；后端按域名区分网站时，填后端要求的 Host |

若后端实际提供 HTTPS：

- 后端协议改为 HTTPS，填写其真实 HTTPS 端口。
- 建议保持 **验证后端证书** 开启。
- **后端 HTTPS 域名（SNI）** 填后端证书对应的域名；它可以不同于后端连接用的 IP。
- 自签名证书可能导致验证失败。优先配置可信证书；关闭验证会降低路由器到后端这一段的身份验证能力，不应作为所有故障的通用解决办法。

点击对话框中的 **保存** 回到服务列表，再点击页面底部的 **仅保存**，才完成向设备保存规则。确认刷新后规则仍在。

## 5. 核对后再开始发布

1. 回到“设置”，检查 **放行端口预览**：区域、地址族、TCP 端口是否仅包含你准备开放的内容。
2. 回到“概览”，使用单项 **测试** 或 **全部测试** 检查已保存后端。它由路由器发起，不等于公网访问测试。
3. 首次发布时，确认设置和服务均已保存，再打开概览中的 **启用** 总开关，阅读并确认界面提示。
4. 检查运行状态、入口状态、各服务状态和入站防火墙结果；失败时不要仅凭一个绿色标签认定配置完成。

如果已经启用，修改后可以用 **保存并应用** 将新配置切换到运行实例；会有短暂连接中断。**这是执行操作，不是预览按钮，也不要依赖随后再弹出一次确认框。** 总开关已启用但当前实例未运行时，它还会直接尝试启动。“停用时保存并应用”只保存，不替代启用总开关。新增服务、修改端口或监听范围时，先“仅保存”并核对，再明确执行。详见[日常操作说明](https://github.com/xiaoqingfengATGH/HomeLede/wiki/HomePublish-日常管理与故障排查)。

## 6. 用外部网络完成验证

用手机关闭 Wi-Fi，使用移动数据访问：

```text
https://nas.example.com:8443
```

逐项检查：

- 打开的是预期 NAS，而不是路由器管理页或其他服务。
- 浏览器证书域名匹配、有效且受信任；不要把点击“继续访问不安全页面”当成验收通过。
- 可以完成正常登录和所需业务动作；不仅是能打开一个首页。
- 若发布了 A 和 AAAA，尽可能分别确认 IPv4 与 IPv6 路径；一次成功可能只用到其中一种。

**家里 Wi-Fi 下成功不等于外网成功**：内网 DNS、NAT 回环或本地路由可能走了另一条路径。概览显示的“公网入口地址”是访问提示，不是独立公网探测结果。若上游把外部端口映射成了另一个值，外部访问也要使用映射后的端口。

## 7. 继续发布其他类型的服务

### 同端口多协议复用，以及多个网站共用入口

HTTPS、HTTP、符合要求的 TLS 透传、一个 SSH 目标和一个 RDP 目标可以共用同一个可配置 TCP 入口（本篇示例为 `8443`，不是固定的 `443`）。修改后同步调整访问地址、上游转发和放行规则。SSH 与 RDP 各自最多一条规则，停用的规则也计数；它们不按域名区分目标。RDP 后端通常使用 TCP `3389`，HomePublish 不转发 RDP UDP。

为每个网站添加服务规则，例如 `photos.example.com` 和 `files.example.com`，分别配置后端。使用 HTTPS 反向代理时，为每个域名选择覆盖它的证书。访问时保留域名，不要用同一个裸 IP 替代。

### TLS 透传

当你需要保留后端 TLS 或双向认证时选择 TLS 透传。填写完整匹配域名和后端地址、端口；TLS 证书由后端提供，不选 HomePublish 的入口证书。

客户端必须以域名连接并发送相应 SNI。普通不发送 SNI 的 TLS 客户端、先明文后升级加密的 STARTTLS、UDP 服务，不能照搬此配置。

### 原生 SSH／RDP 共入口

选择“原生 SSH 共入口”，填写一台目标主机的地址和 SSH 端口，例如 `192.168.10.30`、`22`。SSH 客户端连接的是共享入口端口（示例 `8443`），不是后端 `22`：

```bash
ssh -p 8443 youruser@ssh.example.com
```

`ssh.example.com` 需要另行维护到达入口的 DNS 解析。SSH 不按 HTTP Host 或 TLS SNI 匹配域名；一个共享入口只对应一个原生 SSH 目标，换几个域名也不能区分多个目标。核对 SSH 主机指纹，优先使用密钥认证。

RDP 使用相同的共享入口：在“基本设置”中选择 **RDP 远程桌面共入口**，在“后端设置”填写 Windows 主机地址和实际 RDP TCP 端口（通常为 `3389`）。不填写域名或入口证书；每个入口最多一条 RDP 规则，停用规则也计数。客户端使用 Windows 远程桌面连接：

```powershell
mstsc /v:rdp.example.com:8443
```

其中 `8443` 是 HomePublish 共享入口端口；后端 RDP 服务负责加密、证书和身份验证。此规则只转发 TCP，不转发 RDP UDP。

![SSH／RDP 共入口服务类型选择](https://raw.githubusercontent.com/wiki/xiaoqingfengATGH/HomeLede/images/homepublish/screenshots/09-rdp-basic.png)

*图：RDP 共入口选择示例。配置截图仅展示界面字段，示例值没有保存到设备。*

![RDP 后端设置](https://raw.githubusercontent.com/wiki/xiaoqingfengATGH/HomeLede/images/homepublish/screenshots/08-rdp-backend.png)

*图：RDP 后端地址和 TCP 端口示例；公网客户端仍连接上方的共享入口端口。*

### 独立端口 TCP 转发

选择“独立端口 TCP 转发”，在“接入设置”填写未占用的独立 TCP 监听端口，例如 `15432`，在“后端设置”填写目标地址和端口。当前独立端口同样为 `1024–65535`，不要与共享入口或其他服务冲突。

外部客户端连接“入口地址 + 独立端口”，不是 `8443`。它只转发 TCP，不自动增加业务登录或传输加密；数据库等高风险服务优先考虑 VPN，而非直接公网开放。

---

配置完成后，阅读[日常管理与排障](https://github.com/xiaoqingfengATGH/HomeLede/wiki/HomePublish-日常管理与故障排查)。如果上面还有路由器，请继续[从路由篇](https://github.com/xiaoqingfengATGH/HomeLede/wiki/HomePublish-从路由与旁路由配置)。
