# 从路由篇：上游还有一台路由器

[返回首页](https://github.com/xiaoqingfengATGH/HomeLede/wiki/HomePublish-家庭服务直连发布) · [上一篇：主路由](https://github.com/xiaoqingfengATGH/HomeLede/wiki/HomePublish-主路由配置) · [下一篇：日常管理与排障](https://github.com/xiaoqingfengATGH/HomeLede/wiki/HomePublish-日常管理与故障排查)

## 1. 先分清从路由和旁路由

这里统一称呼：WAN 接上游 LAN 的 Homelede 叫**从路由**；LAN 接主路由 LAN、与其同网段的 Homelede 叫**旁路由**。配置前先找到 **HomePublish 安装在哪台设备、外部请求先到谁、请求从哪个接口进入安装设备**。

| 常见接法 | HomePublish 所在设备的入站侧 | 配置重点 |
|---|---|---|
| 主路由下面再接一台路由器，由它的 WAN 接上游 | 从路由的 WAN，通常属于 `wan` 区域 | 上游转发到从路由 WAN 地址，不是它的下级 LAN 地址 |
| Homelede 作为同网段旁路由，只有 LAN 接主路由 | 旁路由的 LAN，通常属于 `lan` 区域 | 主路由转发到旁路由 LAN 地址，核对回程路径 |
| 光猫路由模式，Homelede 在光猫下面 | Homelede 的 WAN，通常属于 `wan` 区域 | 光猫作为上游，处理其公网 IPv4 与端口转发 |

**不要因为叫“从路由”就一律选 `lan`，也不要因为界面有 `wan` 区域就认定存在可用 WAN 接口。** 本手册截图设备是 LAN 入站示例，不能代表所有拓扑。

后端服务的域名、证书、接入方式和三个编辑页签与[主路由篇](https://github.com/xiaoqingfengATGH/HomeLede/wiki/HomePublish-主路由配置)相同。下面只讲网络差异。

## 2. 同网段旁路由：IPv4 固定转发示例

![光猫桥接，非 OpenWrt 主路由拨号，Homelede 作为旁路由](https://raw.githubusercontent.com/wiki/xiaoqingfengATGH/HomeLede/images/homepublish/topology/05-lan-side.png)

通过 IPv4 访问时，主路由把共享入口的 TCP 流量转给 Homelede 的 LAN 地址；HTTPS、HTTP 和 SSH 共用这一条规则。通过 IPv6 访问时，外网直接连接 Homelede 公网 IPv6，主路由和 Homelede 都需要允许对应端口的流量通过。

图中统一以 `8443` 为例，下面另用外部 `18443`、内部 `8443` 说明端口不同时应如何配置。这些端口都可自行选择，需避开运营商限制并实际验证。

假设主路由的 LAN 是 `192.168.10.1`，HomePublish 旁路由固定为 `192.168.10.2`，NAS 是 `192.168.10.20:5000`。

```text
互联网
  │ 公网 IPv4，外部 TCP 18443
  ▼
主路由：192.168.10.1
  │ 端口转发：18443 → 192.168.10.2:8443
  ▼
HomePublish 旁路由：192.168.10.2:8443
  │ HTTPS 反向代理
  ▼
NAS：192.168.10.20:5000
```

这里刻意用不同端口说明两者的区别：

- **HomePublish 共享入口端口**：`8443`，本机真正监听的端口。
- **主路由外部端口**：`18443`，由上游端口转发管理。
- **外部访问 URL**：`https://nas.example.com:18443`。

如果没有必要，外部与内部都用 `8443` 会更容易记忆。**不要为了匹配外部端口，把本机监听端口填成不存在的上游配置。**

### 步骤一：固定旁路由地址并验证后端

在主路由中为旁路由设置固定租约，或正确配置静态地址、掩码、网关和 DNS。确认 HomePublish 所在设备本身能访问 NAS；不能只验证你自己的电脑能访问。

不要为了发布服务随意更换家庭默认网关，也不要关闭现有代理来代替回程排障。

### 步骤二：配置 HomePublish

按主路由篇完成设置和服务，其中：

| 配置项 | 本例值 |
|---|---|
| 地址族 | IPv4；双栈需另行完成 IPv6 路径 |
| 监听方式 | 自动监听（推荐），或确有需要时指定本机 `192.168.10.2` |
| 共享入口端口 | `8443` |
| IPv4 入站区域 | `lan`，前提是请求确实从此区域进入 |
| 完整域名 | `nas.example.com` |
| 后端 | `192.168.10.20`、`5000`、HTTP |

先“仅保存”，核对放行预览；准备好后再启用发布。

![旁路由示例：LAN 入站区域与监听设置](https://raw.githubusercontent.com/wiki/xiaoqingfengATGH/HomeLede/images/homepublish/screenshots/02-settings.png)

*实机截图中的 `lan` 是这类拓扑下的示例。地址族、端口、证书仍以你自己的配置为准。*

### 步骤三：在主路由添加端口转发

到**上游主路由自己的管理页面**，添加精确规则：

| 上游规则字段 | 本例填写 |
|---|---|
| 协议 | TCP |
| 外部端口 | `18443` |
| 内部目标地址 | `192.168.10.2` |
| 内部目标端口 | `8443` |

不同路由器可能把它叫作“端口转发”“虚拟服务器”或“端口映射”。HomePublish 本机放行不会替你配置这条上游规则。

不要用“DMZ 主机”或全端口开放替代一条精确规则。共享入口中的 HTTPS／SSH 共同经过这条 TCP 转发；独立端口 TCP 服务则要单独配置对应端口。

### 步骤四：DNS 指向主路由的公网 IPv4

`nas.example.com` 的 A 记录应是主路由真正可达的公网 IPv4，**不是** `192.168.10.2`，也不是 NAS 的私网 IP。

ddns-go 会自动检测地址并更新域名记录。使用旁路由上的 ddns-go 时，核对它实际检测和发布的地址；不要假定选中了 LAN 接口就能得到公网 IPv4。最后在域名平台或解析查询中检查记录。

### 步骤五：外部网络验证

手机关闭 Wi-Fi，访问 `https://nas.example.com:18443`。同时检查证书、正确业务页面和登录流程。HomePublish 概览中按本机端口生成的访问提示，可能仍显示 `8443`；它并不知道上游改成了 `18443`。

## 3. 从路由：WAN 接上游 LAN

### 光猫拨号，Homelede 作为从路由

![光猫拨号，Homelede 作为从路由](https://raw.githubusercontent.com/wiki/xiaoqingfengATGH/HomeLede/images/homepublish/topology/02-ont-dial.png)

通过 IPv4 访问时，在光猫上把共享 TCP 入口转发到 Homelede 的 WAN 地址。前提是光猫有真公网 IPv4，且运营商允许对应端口。

### 光猫桥接，非 OpenWrt 主路由拨号

![非 OpenWrt 主路由拨号，Homelede 作为从路由](https://raw.githubusercontent.com/wiki/xiaoqingfengATGH/HomeLede/images/homepublish/topology/03-other-main.png)

上游可以是小米等普通家用路由器，不要求使用 OpenWrt。共享入口只需配置一条 TCP 转发到 Homelede 的 WAN 地址；独立端口服务另配规则。

例如主路由 LAN 是 `192.168.10.1`，从路由 WAN 是 `192.168.10.2`，从路由下级 LAN 是 `192.168.20.1`，NAS 位于 `192.168.20.20`。

```text
外部 → 主路由 TCP 转发 → 从路由 WAN:8443
                           │ HomePublish
                           ▼
                     下级 NAS:5000
```

与旁路由示例相比只需抓住三个关键点：

1. 上游转发目标是**从路由 WAN 地址** `192.168.10.2`，不是 `192.168.20.1`。
2. HomePublish 入站区域通常选择该 WAN 所在的 `wan`，不是一律选 `lan`。
3. 后端地址填从路由能够访问的下级 NAS 地址 `192.168.20.20`。

### 光猫拨号，主路由又做一层地址转换

![光猫拨号加主路由双层转发，Homelede 作为从路由](https://raw.githubusercontent.com/wiki/xiaoqingfengATGH/HomeLede/images/homepublish/topology/04-double-nat.png)

通过 IPv4 访问时，要先在光猫把共享入口转发到主路由的 WAN 地址，再由主路由转发到 Homelede 的 WAN 地址。**两层都要配置，不是整条链路只配一次。** 如果再多一层，也要检查那一层。最外层如果仍是运营商大内网 IPv4，在家里添加转发规则也不能让外网直接访问。

## 4. 从路由的 IPv6：看路由与放行，不照搬 IPv4 映射

通过 IPv6 访问时，外网连接的是 Homelede 自身的公网 IPv6。流量仍会经过光猫和上游路由，但不需要照搬 IPv4 那种“公网地址转发到内网地址”的配置。你需要确认：

1. **HomePublish 安装设备自身**具有可从公网路由到达的 IPv6；主路由有 IPv6 不代表从路由也有。
2. 上游能把该 IPv6 的流量送到安装设备。二级路由可能需要正确的前缀委派及路由；同网段旁路由也要确认地址和邻居发现正常。
3. 上游 IPv6 防火墙允许到该设备、该 TCP 端口的入站流量，HomePublish 本机也在实际入站区域放行。
4. AAAA 记录指向 **HomePublish 安装设备的公网 IPv6**，不是主路由自己的地址，也不是 NAS 的地址。
5. 外部客户端具备 IPv6 连通性。

外部可以用 IPv6 访问 HomePublish，再由 HomePublish 通过 IPv4 访问 NAS；NAS 不一定要有公网 IPv6。这是应用转发，不是把整个家庭网段转换成 NAT64。

只验证通过 IPv4 时，暂时不要发布一个不可达的 AAAA；反之亦然。错误的另一类解析可能让部分客户端偶尔卡顿或访问失败。

## 5. 旁路由常见的“去得了、回不来”

如果内部后端测试成功，外部却超时，按数据路径检查：

- 主路由有没有收到外部请求，转发目标和端口是否正确。
- 请求有没有到达 HomePublish 的实际监听地址和入站区域。
- 旁路由默认路由和策略路由是否把响应送回正确上游。
- 代理、分流、多 WAN 或防火墙策略有没有影响该连接。
- 外部使用的地址族和 DNS 记录是否与已验证路径一致。

不要把“页面显示运行中”当成上游转发成功，也不要为了排障直接全关防火墙。先缩小到一个服务、一个地址族、一个端口，逐层核对。

## 6. 没有可用直连路径时

如果没有公网 IPv4，也无法得到可入站 IPv6，先与运营商确认可选方案，或评估 HomeTunnel 等独立方案。**本手册介绍固定端口直连，不包含 UPnP、STUN 或自动回退中继的配置步骤。** HomePublish 不会因为你保存了服务，就自动改好所有上游设备。

## 从路由配置完成清单

- [ ] 认清旁路由（LAN 接上游 LAN）和从路由（WAN 接上游 LAN）的区别。
- [ ] 固定 HomePublish 安装设备的上游可达地址。
- [ ] 选对实际入站区域，而不是照抄 `lan` 或 `wan`。
- [ ] IPv4：上游只转发需要的 TCP 端口到 HomePublish。
- [ ] IPv6：有公网地址、路由和逐层入站许可。
- [ ] A／AAAA 指向相应的公网入口，不发布未打通的地址族。
- [ ] 用外部网络验证证书和业务访问，而不只做后端测试。
- [ ] 删除服务时同步检查上游映射与 DNS，避免遗留入口。
