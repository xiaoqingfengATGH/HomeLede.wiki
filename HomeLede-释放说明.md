[版本下载点这里](https://github.com/xiaoqingfengATGH/HomeLede/wiki/HomeLede%E7%89%88%E6%9C%AC%E5%8F%91%E5%B8%83)

[快速设置指南](https://github.com/xiaoqingfengATGH/HomeLede/wiki/HomeLede-%E5%BC%80%E7%AE%B1%E6%89%8B%E5%86%8C)

### v2026.10.24

基于 OpenWrt 24.10.5，内核版本6.18.55。

+ 主题与界面
  - infinityfreedom-ng 主题完善标准 LuCI 多语言支持，中文翻译通过语言包提供，支持中英文切换。
  - 优化配色及部分页面的文字对比度。
  - 调整服务菜单顺序：ACME、HomePublish、HomeTunnel、全能推送、Docker容器管理、HomeKMS。

+ 状态驾驶舱
  - HomeStatus 增加 HomeLede 固件版本标识，同时显示 OpenWrt 版本、硬件架构及内核版本。
  - 修复版本修订号重复显示的问题，系统信息弹窗同步显示固件版本。
  - 完善 Home 系列应用的运行状态探测，并修正探测脚本目录权限。

+ 家庭服务与远程接入
  - HomePublish 完善家庭服务发布能力，支持 HTTPS／HTTP／SSH 同端口复用及 RDP 共享入口，整合 DDNS、防火墙与上游 Host 配置。
  - 修复 HomePublish 大请求体处理及部分上游超时问题，完善控制面自愈和重启恢复。
  - HomeVPN 修正客户端 UDP 封装设置，改善 NAT 环境下的连接兼容性。
  - 内置 HomeKMS，替代旧版 vlmcsd 菜单入口。

+ 系统与构建
  - 修复 x86 固件镜像备份 GPT 的打包问题。
  - 完善首次启动的文件系统及自动挂载处理，默认禁用 mwan3，避免未配置时干扰网络。
  - 集成 open-vm-tools 13.1.0，便于 VMware 虚拟化环境管理。
  - 更新各软件源及相关组件，生成 EFI IMG、QCOW2、VDI、VHDX、VMDK 等镜像格式。

> 本版使用当前的网络分流与 DNS 配置，不再沿用旧版复合 DNS、mosdns 与 AdGuardHome 组合方案。升级前建议备份配置，跨大版本升级请先阅读[配置备份还原指南](https://github.com/xiaoqingfengATGH/HomeLede/wiki/HomeLede-重刷固件-配置备份还原指南)。

---

> **历史版本说明**：以下为 HomeLede 2024 及之前版本的发布记录。其中的复合 DNS、AdGuardHome 去广告及账号配置描述仅适用于对应旧版；当前版本不再采用旧版复合 DNS 方案，也不再预置去广告服务。历史记录保留原样，不代表当前版本的内置功能或默认配置。

### v2024.08.03

内核升级至6.6.40

+ DNS套件
  - mosdns： 会自动根据/usr/share/v2ray目录中geosite.dat及geoip.dat生成分流解析配置。可以在Passwall2的规则管理中更新这两个文件。
  - AdGuardHome: 控制台入口 会自动出现在DNS菜单下 默认路径是 路由IP:3000 用户名root，密码password

+ 分流软件
  - Passwall2 以XRay为分流入口，默认的XRay分流DNS没有做到目标域名由指定的远程服务器解析，本次更新重构了DNS解析规则。使得mosdns会按照passwall2配置的分流规则进行分流解析，且需要代理的域名由指定远程节点解析，而不是默认由passwall2默认远程节点解析，实现了最优远程访问。
  - 软件包提供 Passwall 1代，SSR Plus, OpenClash，如需要可以自行安装，也可以使用固件私有软件源实现全自动安装。
    需要注意，本固件开箱即用仅适配了mosdns及passwall2，安装其他分流软件可能需要额外设置，熟悉此方面知识的用户可以尝试。
  - 所有底层传输协议软件包已经拉到最新。

+ 全新UI- infinityfreedom-ng

  经过多次迭代，已经趋于稳定

  - 增加了软件描述详情窗口，当软件详情过长，页面显示不下时，点击详情将以弹窗展示，解决说明过长看不到的问题。
  - 调整dropbear，防火墙页面网络接口显示样式

### v2024.07.24

内核升级至v6.1.100

+ DNS套件
  - mosdns ： 版本5.3.1，负责海内外分流解析。已经与PSW2深度集成，采用PSW2 XRay核心分流时，会自动根据规则调整配置，无需手动配置。
  - AdGuardHome ： 升级至 v0.107.52，默认启用广告过滤，过滤规则可自行设置。用户名root，密码password。在菜单DNS下。

+ 分流软件
  - Passwall2 基于XRay全面重构，结构及逻辑包含加速效果相比上一代提升很大。其中DNS部分已经由固件自带Mosdns接管。
  - SSR Plus 软件包提供，在固件内置tinyWorld源中，也可以在固件版本软件包对应目录中找到自行安装。需要注意，固件没有和SSR Plus进行深度集成，安装后需要自行配置。
  - 所有底层传输协议软件包已经拉到最新。

+ DDNS
  - 引入DDNS go，保留传统的脚本DDNS，DDNS go对于国内DNS服务商更加友好易用，欢迎试用。

+ 全新UI
  - 提供全新现代化UI，适应多种客户端使用。

+ 其他
  - 升级固有软件版本到最新
  - 精简掉使用频率极低的软件包

### v2022.05.10

内核升级至v5.15.38

+ DNS套件
  - smartdns : 国内DNS组，小幅更新，使用TCP443及PING测速。鉴于国内ISP DNS劫持行为愈发严重，默认内置DNS全部采用DOH协议。
  - dnscrypt-proxy2: 升级至 2.1.1 调整内置DNS，全部采用DOH协议，无过滤，无logging，来自全球著名服务商，以及地点分布在台湾省，新加坡，日本等地区的服务商。
  - chinadns-ng ： 小幅更新。修改无法更新内置网址脚本缺陷（[来自 SakuraFallingMad](https://github.com/SakuraFallingMad)）。
  - AdGuardHome ： 升级至 v0.107.6，默认不启用广告过滤。如需要请登录后打开。

+ 分流软件
  - Passwall 升级至 4.5.4-2 xiaoqingfengMod 适配HomeLede内置DNS方案，支持PSW全部模式（中国列表以外，中国列表，防火墙表，全局）
  - HomeClash 升级至 v0.45.06-beta-xiaoqingfengMod
  - SSR Plus 升级至 184-9 2022.05最近版本

+ 分流底层组件
  - V2ray 版本【 5.0.5 】  
  - Xray 版本【 1.5.5 】
  - Trojan-Go 版本【 0.10.6 】
  - Brook 版本【 20220406 】
  - Hysteria 版本【 1.0.3 】

+ 内置组件
  - Upnp ： 完美兼容BitComet、Emule、360摄像头等设备，新型设备（如游戏设备）请考虑启用TurboAcc中的锥形NAT。
  - Qos Nftables： 内置常见小包协议流量优先 策略，开启后可明显改善较重网络负载下（如开启大量链接的P2P软件，BT，PT），其他设备上网体验。
  - 内置infinityfreedom主题：适配固件内插件，调整配色及提示文字，保证暗黑风格条件下显示舒适。
  - docker : 升级至20.10.12
  - luci-app-dockerman : 升级至 v0.5.25-1
  - 京东签到：21.09最新
  - watchcat ： 修正luci配置写入位置错误的问题，清除默认配置。
  - 另有几十项升级略...

### v2021.10.03

内核升级至v5.4.150

**提示：如果使用固件内置的DNS方案，请勿开启TurboAcc中的DNS缓存**

+ DNS套件
  - smartdns : 升级至Release31.2020.05.11
  - 移除dnsmasq-chinalist
  - dnscrypt-proxy2: 升级至 2.1.0-2 调整内置DNS，新增4个DNSCrypt协议服务器

+ 分流软件升级
  - Passwall 升级至 4.36-1-xiaoqingfengMod 适配HomeLede内置DNS方案，关闭内置方案后，可以使用100% PSW DNS方案
  - HomeClash 升级至 0.43.06-beta-xiaoqingfengMod
  - SSR Plus 升级至 184-9 2021.10.02

+ 分流底层组件
  - xray-core: 升级至 1.4.5-2
  - v2ray-core: 升级至 4.42.2-13
  - trojan-go: 升级至 0.10.6
  - kcptun： 升级至20210624-1
  - brook: 升级至 20210701

+ 内置组件
  - docker : 升级至20.10.8-2
  - luci-app-dockerman : 升级至 v0.5.25-1
  - 京东签到：升级至09.19
  - 主题luci-theme-edge：升级至09.19
  - mwan3 : 升级至 2.10.12
  - watchcat ： 修正luci配置写入位置错误的问题
  - nlbwmon : 升级至 2021-09-01-1
  - 另有几十项升级略...

+ 软件包
  - 网易云音乐：更新至10.01
  - Server酱（luci-app-serverchan）: 升级至2.01.4-9
  - 阿里云网盘WebDav：luci-app-aliyundrive-webdav
  - qbittorrent: 升级至 v4.3.8

### v2021.06.13

内核升级至v5.4.124

+ DNS套件
  - AdGuardhome 升级至 v0.106.3
  - chinadns-ng : 升级至 1.0-beta.25-1-xiaoqingfengMod
  - smartdns : **降级至Relese31-20200910**

+ 分流软件升级
  - Passwall 升级至 4-24-xiaoqingfengMod 重新调整适配至HomeLede内置DNS解决方案逻辑
  - HomeClash 升级至 0.42.05-beta-xiaoqingfengMod
  - SSR Plus 升级至 2021.06.03

+ 分流底层组件
  - xray-core: 升级至 1.4.2
  - xray-plugin: 升级至 1.4.2
  - trojan-go: 升级至 0.10.2
  - brook: 升级至 20210401

+ 内置组件
  - docker : 升级至20.10.7
  - luci-app-dockerman : 升级至 v0.5.17
  - luci-app-beamInDocker: 调整beam容器内置的dns配置
  - miniupnpd : 升级至 2.2.2-2
  - mwan3 : 升级至 2.10.9-1
  - luci-app-jd-dailybouns : 同步至 2021.06.13
  - 多线多拨（luci-app-syncdial）：修正在线线路检测错误问题
  - openssl: 升级至 1.1.1k
  - v2ray-plugin: 升级至 4.37.0
  - haproxy: 升级至 2.2.11
  - netdata : 升级至 1.29.3
  - golang ：升级至1.16-3
  - luci-app-mwan3 调整中文翻译
  - luci-app-uhttpd 调整中文翻译

+ 软件包
  - 网易云音乐：Fix go unblockmusic can't change provider (#6616)
  - UU加速器（uugamebooster）: 升级至 2.9.0
  - 迅雷加速器（luci-app-xlnetacc）: 升级至 1.0.5 (#6622)
  - 百度网盘（baidupcs-web）: 升级至 v3.7.3
  - Server酱（luci-app-serverchan）: 升级至 1.84-9
  - rblibtorrent: 升级至 v1.2.13
  - qBittorrent: 升级至 v4.3.4.1
  - strongswan :  升级至 5.9.1-8

### v2021.03.20

内核升级至v5.4.105，内置分区扩充至2G。

软路由建议内存容量:2G

+ 上线VPN解决方案——HomeConnect 1.2 ，支持PC、手机、平板全终端接入。 [使用说明](https://github.com/xiaoqingfengATGH/HomeLede/wiki/%E7%8E%A9%E8%BD%ACHomeLede-HomeConnect%E5%9B%9E%E5%AE%B6)
+ Beam默认集成至PSW，PSW默认启动，0配置上网。
+ 为HomeClash内置Beam配置，启用Clash即可使用。**PSW、HomeClash不可以同时开启，如果使用HomeClash，请一定关闭PSW之后再使用**
+ Docker限制每个容器默认日志容量至10M，避免长时间运行容器占满硬盘。[手动清理方法请参考FAQ](https://github.com/xiaoqingfengATGH/HomeLede/wiki/%E5%B8%B8%E8%A7%81%E9%97%AE%E9%A2%98#%E4%B8%BA%E4%BB%80%E4%B9%88%E5%9B%BA%E4%BB%B6%E4%B8%80%E9%87%8D%E5%90%AF%E5%90%84%E7%A7%8D%E9%85%8D%E7%BD%AE%E5%B0%B1%E6%81%A2%E5%A4%8D%E9%85%8D%E7%BD%AE%E9%83%BD%E4%BF%9D%E5%AD%98%E4%B8%8D%E4%B8%8A)
+ 默认禁用SFE（如果SFE在您的环境运行向来稳定，可按需开启）
+ 允许通过Web界面刷机
+ 调整smartdns内置dns列表顺序
+ 调整dnscrypt-proxy内置海外组DNS
+ 调整PSW中直连/代理列表内容，海外DNS全部代理
+ dnsmasq-china-list：全部使用smartdns国内组解析
+ 内置京东签到： luci-app-jd-dailybonus

+ DNS组件升级
  - AdGuardHome 升级至 v0.105
  - chinadns-ng : 升级至 1.0-beta.24-3-xiaoqingfengMod
  - smartdns ：升级至 Release33-20210131-xiaoqingfengMod

+ 分流软件升级
  - 增加Beam(Docker) 1.0
  - Passwall 升级至 4-17-20210314-xiaoqingfengMod
  - HomeClash 升级至 0.42.03-beta-xiaoqingfengMod
  - SSR Plus 升级至 183-9

+ 分流软件底层组件
  - Xray： v1.4.0
  - v2ray 不再集成
  - kcptun: 20210103-1
  - Trojan-Go:0.8.2
  - Brook: 20210214

+ 内置组件
  - homeredirect : 升级至 1.2 稳定性改进
  - infinityfreedom主题：升级至1.5，适配多种热门软件
  - luci-lib-docker : 升级至 2020.7.12
  - luci-app-dockerman : 升级至 2020.11.24
  - miniupnpd : 升级至 2.2.1-1
  - docker : 升级至 20.10.5
  - base-files : 升级至 240
  - UnblockNeteaseMusicGo : 升级至 0.2.5
  - WiredGuard : 升级至 1.0.20200908
  - frp : 升级至 0.34.3
  - vmware tools : 升级至 11.2.0 解决内存泄露问题
  - dnsmasq ：升级至 2.82-10
  - dropbear ：升级至 2020.81-2
  - umdns ：升级至 4 2020-10-26
  - uhttpd ：升级至 3 2020-11-23
  - ppp ： 升级至 6 2020-10-03 支持并发多拨
  - lldpd : 升级至 1.0.7-1
  - hostapd : 升级至 22 2020-06-08
  - mwan3 : 升级至 2.10.8
  - luci-app-netdata : 升级至 1.0-3
  - luci-app-chinadns-ng : 升级至 1.1-7-xiaoqingfengMod
  - netdata : 升级至 1.29.1-1 屏蔽无效监控项
  - luci-app-jd-dailybound: 1.0.5-20210316

+ 软件包
  - luci-app-serverchan : 升级至 1.80-8
  - luci-app-uugamebooster ： 新增包 1.0-8
  - luci-app-aliddns : 升级至 0.4.0-1
  - nlbwmon : 升级至 3

+ 内置主题
  - luci-theme-argon : 升级至 1.7.0-20210320
  - luci-theme-edge : 升级至 2.5-20210320

### v2020.09.05

内核升级至v5.4.61

+ **提供私有软件源服务器解决方案，实现自动化软件安装**（[介绍请点击这里](./HomeLede-%E5%BC%80%E7%AE%B1-%E5%9F%BA%E7%A1%80%E6%93%8D%E4%BD%9C-%E5%AE%89%E8%A3%85%E8%BD%AF%E4%BB%B6-%E9%80%9A%E8%BF%87%E7%A7%81%E6%9C%89%E8%BD%AF%E4%BB%B6%E6%BA%90%E6%9C%8D%E5%8A%A1%E5%99%A8))
+ **发布原创端口转发工具HomeRedirect，解决NAT环回问题。**[介绍看这里](https://github.com/xiaoqingfengATGH/HomeLede/wiki/%E7%8E%A9%E8%BD%ACHomeLede-%E7%AB%AF%E5%8F%A3%E8%BD%AC%E5%8F%91)

#### 内置组件

+ luci-app-passwall 升级至 3.9-xiaoqingfengMod-54 2020.09.05（Lienol已经将Passwall等等一系列软件源转送至xiaorouji维护）
  - 提供HomeLede内置DNS方案集成，免配置DNS直接使用
  - 修正了kcptun、trojan-go等等缺陷，支持v2ray VLESS协议
  - 支持Server模式
+ OpenClash升级至v0.39-8
  - 升级Dashboard，升级三种内核，支持混合模式
+ vlmcsd 升级至 svn1113-65228e5（这是干嘛的？[看这里](https://github.com/xiaoqingfengATGH/HomeLede/wiki/%E7%8E%A9%E8%BD%ACHomeLede-VLMCSD)）
+ passwall 升级至 xiaoqingfengMod-30-20200806
+ openclash 升级至 v0.39.6-beta
+ v2ray 升级至 4.27.5
+ brook 升级至 v20200801
+ mwan3 升级至 2.8.12-1
+ ttyd 升级至 1.6.1-3
+ smartdns 升级至 Relese31-2020.08.02
+ docker-ce 升级至 19.03.12-5
+ haproxy : 升级至 2.2.2-1
+ ddns-scripts 升级至 2.7.8-21
+ vim : 升级至 8.2-1
+ firewall 升级至 2020-07-25
+ unrar : 升级至 5.9.4-1
+ wireguard 升级至 1.0.20200729
+ fstools 升级至 2020-06-17
+ libupnp : 升级至 1.14.0-1

#### 软件包

+ UnblockNeteaseMusicGo升级至 0.2.4 
+ netdata 升级至 v1.23.2
+ luci-app-ssr-plus 升级至 08.06
+ luci-theme-edge 升级至 1.8-20200725
+ 新增主题luci-theme-argon（背景图片随Bing每日更换）
+ luci-app-ssr-plus 同步至2020.09.05最新
+ luci-app-diskman 升级至 v0.2.10
+ luci-app-zerotier 升级至1.0-20


### v2020.07.24（测试版）

本次释放两个内核版本：
- 基于7月初v4内核主代码，内核升级至4.19.134，配合HomeLede截止2020.07.24最新软件包（对应于HomeLede源码仓库master分支）
- 基于近期v5内核主代码，内核升级至5.4.51,配合HomeLede截止2020.07.24最新软件包（对应于HomeLede源码仓库k5分支）

两个版本软件包组成完全相同，部分软件包版本略有差异。

#### 内置组件
+ AdGuardHome 升级至v0.103.3
+ 内置分流链接转换器升级版本subweb-> 20200702 subconvert-> 0.6.1-9f67b90
+ 多线负载均衡 mwan3 升级至2.8.11
+ 新增简约风格主题luci-theme-edge
+ docker-ce升级至19.03.12-3，修正docker-ce不能自启动问题
+ passwall升级至3.9-xiaoqingfengMod-21 20200723
  - 界面更新
  - brook: bump to v20200701
+ clash支持ssr，随机内核升级至2020.07.24最新

#### 软件包
+ ssr-plus升级至2020.07.24



### v2020.07.18

**重大升级：内核升级至v5.4.50**

- 重大升级，请重新刷机
- HomeLede 源码仓库主分支（master）仍旧是4.19.123内核，最后一个tag v2020.07.02是最近验证编译通过的v4.19.123版本
- HomeLede v5.x内核源码由k5分支维护

已验证正常工作功能（欢迎补充反馈）

- 综合DNS方案：AdGuardHome、dnsmasq（附带dnsmasq-china-list加速脚本）、chinadns-ng、smartdns、dnscrypt-proxy2

- UPnP - 摄像头、Steam、BitComet、迅雷X、电驴

- Docker 以及图形界面

- DDNS - noip.com 、dnspod.cn 正常

- SSH - 密码、Ed25519认证、Sftp传输文件

- Passwall - VPS + HomeLede内置海内外解析模式 + 访问控制  + 黑白名单

- HomeClash - VPS

- IPSec VPN − ikev1 苹果、安卓接入（不使用家庭网络IP地址），ikev2 win10，与passwall协同工作

- PPPoE 拨号

- 单线多拨

- 多拨负载均衡（mwan3）

- 防火墙 - 端口转发（至内网主机、TCP及UDP）、端口开放

- 定时任务

- 挂载 SMB/CIFS 网络共享文件夹，命令行mount.cifs

- Turbo ACC 网络加速

  ![](https://github.com/xiaoqingfengATGH/HomeLede/wiki/v5Test/10.UPnP1.jpg)

  ![](https://github.com/xiaoqingfengATGH/HomeLede/wiki/v5Test/10.UPnP2.jpg)

#### 内置组件

+ dnsmasq-china-list 升级至 1.0-6

  支持从国内源更新配置，支持下载配置完整性校验，彻底规避配置文件下载不完整导致dnsmasq异常

+ smartdns 升级至 Release31-20200712

  增加了4组国内非UDP 53 DNS服务器

+ **Passwall凤凰涅槃，重新回归！升级至3.9-xiaoqingfengMod-19  20200717**
  
  + 支持直接使用HomeLede内置海内外分流解析
  + 支持劫持Dnsmasq上游
  + 优化tcping逻辑
  + socks节点可选择同tcp节点
  + 修复passwall服务端初始化问题
  + 优化passwall订阅脚本
  + 适配HomeLede暗黑系风格界面
  + 支持使用v2ray 实现分流
  + 支持trojan go
  + 支持trojan plus

![](https://github.com/xiaoqingfengATGH/HomeLede/wiki/PSW/v20200718.jpg)

![](https://github.com/xiaoqingfengATGH/HomeLede/wiki/PSW/20.v2ray_shunt.png)

+ HomeClash 升级至 v2020.07.18
+ KCPTUN 升级至v20200701
+ miniupnpd 升级至 2.1.20200510-5
+ mwan3升级至2.87-1
+ dropbear升级至2020.80-1
+ dnscrypt升级至2.0.44
+ docker-ce升级至19.03.12-2
+ luci-app-dockerman 升级至 2020.07.16
+ ttyd升级至1.6.0-2
+ luci-app-ttyd升级至1.0-3
+ sqm-scripts升级至1.4.0-8
+ 增加kmod-shortcut-fe 高通开源 转发加速
+ v2ray升级至 4.26.0
+ trojan 升级至0.81
+ 增加snmpd 5.8-1 （解决做旁路由时，爱快显示mac地址冲突问题）
+ 增加wiredguard

#### **软件包**

+ SSR+ 升级至 20200709
+ 网易云音乐解锁 Go 版本，也可以选择高音质了
+ qBittorrent 升级到 v4.2.5
+ luci-app-serverchan 升级至1.78-8
+ frps增加ACL，兼容最新LUCI标准

#### **优化及缺陷修正**

- IPSec VPN Server 可完美与各种分流软件共存（无需Docker版本，替刚开发的Docker版本默哀...）
- docker-ce 移除iptables规则时不会输出错误信息
- docker-ce 无法使用预置配置
- CPU 评分算法更新
- 修复 CPU 温度显示及调整显示内容
- IPSec VPN Server Docker版升级，修正接入用户管理无效的缺陷
- HomeClash默认不启动UDP转发
- PSW 订阅错误

#### **驱动**

+ 支持RTL8125B 2.5G网卡
+ 支持Mellanox Connect-X 40Gbps 网卡

### v2020.06.20

#### **内置组件升级**

+ 增强原生 IPSec VPN Server，实现一个服务端全终端接入（安卓、苹果、Windows、Mac）。

  + 支持IKEv2协议与Mschapv2认证，装备证书后实现Windows10接入。

  + 支持自定义VPN客户端IP地址

  + 支持自定义VPN客户端DNS

  + 支持VPN客户端直接使用家庭网络IP（直接使用家庭网络DHCP）

    **仅适合实现快速接入家庭网络，不适合VPN客户端共享家庭局域网中各种分流（PSW、Clash等）软件，如需要与分流协同工作，请使用Docker版**。

+ 提供基于Docker的IPSec VPN Server方案，实现一个服务端全终端接入（安卓、苹果、Windows、Mac）。

  + 支持自定义VPN客户端IP地址
  + 支持自定义VPN客户端DNS
  + 支持与Clash、PSW协同工作，可实现VPN客户端共享家庭分流环境

    **IPSecVPN 应用方法请参考 -> [HomeLede IPSec VPN使用说明](https://github.com/xiaoqingfengATGH/HomeLede/wiki/%E5%A6%82%E4%BD%95%E4%BD%BF%E7%94%A8IPSecVPN%E5%AE%9E%E7%8E%B0%E5%A4%9A%E7%AB%AF%E6%8E%A5%E5%85%A5%E5%AE%B6%E5%BA%AD%E7%BD%91%E7%BB%9C)**

+ dropbear支持ed25519密钥

+ docker升级至19.03.9

+ upnp小版本升级改善热插拔及接口处理逻辑

+ 可道云更新至2020.06.15

+ 分流底层组件升级

  + v2ray 4.24.2
  + ipt2socks 1.1.3
  + trojan 1.16.0

+ 分流组件

  + HomeClash规则例行升级，内核更新至2020.06.20最新

#### **内置组件新增**

+ 集成订阅地址转换器，可以转换各种分流软件代理格式 入口：http://192.168.1.1:10086/list
+ Docker图形客户端——dockerman v0.5.13
+ 支持7z格式压缩包解压

#### **软件包**

+ helloworld更新至2020.06.15
+ 增加KVM虚拟化QEMU Guest Agent
+ 网易云音乐解锁升级至2.3.5-6
+ frpc支持http2http
+ nextdns 升级至1.6.3

#### **优化及缺陷修正**

- 修正luci放弃配置更改页面，返回路径错误
- 调整防火墙及DDNS日志查看页面样式
- dnsmasq-china-list支持配置自动更新
- 调整AdGuardHome默认过滤列表，增补不过滤白名单

#### **驱动**

+ 提供Realtek r8168 GBE eth 网卡驱动



### v2020.05.27 Clash 预览版
+ 集成Clash作为分流首选软件，提供定制客户端HomeClash（基于openclash）,提供HomeClash分流规则（规则简介：https://github.com/xiaoqingfengATGH/homeclash/wiki/HomeClash%E8%A7%84%E5%88%99%E4%BB%8B%E7%BB%8D）
+ 提供开箱即用方案，可免除繁琐配置快速应用Clash（https://github.com/xiaoqingfengATGH/HomeLede/wiki/HomeLede-20200527-Clash%E9%A2%84%E8%A7%88%E7%89%88--%E5%BF%AB%E9%80%9FClash%E5%BC%80%E5%90%AF%E8%AF%B4%E6%98%8E）
+ 原4级DNS方案与Clash无缝集成，启动，关闭Clash无需调整DNS方案，仍旧可实现去恶意+分流解析+速度优选
+ 内置主题InfinityFreedom针对多款软件提供定制样式
+ 支持SQM、NFT Table QOS
+ 软件包-网易云音乐解锁升级，解决luci-app-frpc无权限问题，luci-app-adbyby-plus升级
+ 内核升级至4.19.122
+ ipt2socks升级至1.1.2
+ 修正并发多拨一个缺陷

### v2020.05.10
+ SmartDNS升级至Release31（2020.05.04），国内组DNS采用TCP 443及80端口测速
+ 增加家庭网络接入管控，可基于MAC黑白名单，按访问网站地址，按时间段控制设备接入
+ 系统DDNS功能重新开启阿里云解析脚本
+ 修正独立阿里云DDNS解析程序没有执行权限问题（注意：本应用已经停止更新，最近更新是2018年，仅为考虑部分网友使用习惯，失效后将移除）
+ 增加对谷歌国内站点dns加速解析脚本
+ 新增DNS菜单入口 ，汇总DNS相关软件
+ IPSec \/PN升级至5.8.4
+ Docker小版本升级
+ 软件包：网易云音乐解锁升级、NextDNS升级至1.5.7，酸酸乳等
+ 调整MWAN3在线检测地址配置，不再使用可能导致误判的海外地址
+ 修改部分默认设置，LAN DNS默认指向127.0.0.1，使用固件内置综合DNS方案
+ 百度网盘应用以软件包形式提供（已经长时间不更新，虽然可以使用但速度很慢，使用价值降低）

### v2020.04.29
+ 解决部分海外域名无法解析问题。4.26将海外组DNS替换为https dns proxy，但https dns proxy稳定性不佳，时有高CPU占用率情况出现，本次更新将海外组DNS由https dns proxy变更为dnscrypt-proxy。替换后，海外组解析稳定，google.com解析恢复正常。
+ 调整chinadns-ng发包策略以及smartdns、dnscrpty-proxy域名缓存策略。
+ smartdns更新至2020.4.19版本
+ 调整DNS各组件启动顺序
+ 切换aliyunddns应用，至坛友反馈有效的版本（感谢qqzwqq）

### v2020.04.26
+ 调整了DNS方案，引入https dns proxy作为海外组DNS入口，不再使用SmartDNS的第二DNS。
+ 移除了失效的国内DNS
+ 升级IPSec xPN
+ chinadns-ng升级至2020.4.10，更新chnroute，chnlist......list
+ Kcptun Luci App升级最新版
+ 提供单独的阿里云DDNS插件（解决DDNS内置阿里云无效问题）
+ WAN口支持PPTP及L2PT
+ 附加软件包：新增udpxy、pptp server、pppoe relay升级acme，还有部分组件包进行批量升级
+ InfinityFreedom主题优化显示细节及主流内核浏览器显示效果微调
+ 增加了固件主分区容量（推荐重新刷入！）


### v2020.04.19
+ 更新chinadns-ng至1.0-beta22
+ 提供定制infinityfreedom主题（HomeLede原创）
+ 修正IPSec接入家庭局域网后无法访问路由本身的问题
+ 内核升级4.19.115
+ 软件包frp升级

### v2020.04.12
+ 国内域名加速脚本升级至2020.04.11
+ smartdns升级至2020.04.06
+ Upnp 默认开启IGDv1模式
+ 提供图形化CIFS/SMB协议共享（NAS、Windows共享）目录挂载工具
+ 使用WatchCat替换原有定时重启功能（WatchCat可以在断网超过一段时间之后或者按固定时间重启，功能超过原定时重启功能）
+ kcptun 升级至 20200409
+ 软件包qBittorrent升级至v4.2.3,PSW升级3.6-40，酸酸乳+升级
+ 以软件包形式临时提供aliddns独立应用，解决少部分坛友反馈内置ddns中阿里ddns失效的问题
+ 软件包提供acme（Let's Encrypt 证书自动更新），accesscontrol（访问控制），airplay2（苹果airplay2协议支持），Diskman（管理RAID4，5，6），music-remote-center（远程控制音乐播放），多种BT下载工具等等应用（尚有一些，就不一一列出了，请在固件下载中查看软件包列表）

### v2020.04.06
+ 以软件包形式提供ServerChan（微信推送）
+ PSW升级，解决订阅导致无法上网问题
+ 升级多线负载均衡组件
+ 禁用AdGuard DNS缓存（改善PSW开启关闭时对DNS变化感知速度）
+ Docker不再开启seccomp
+ 按要求重新打开IPV6

### v2020.04.04
+ 修正国内域名加速脚本部分缺陷
+ 内置打印机共享，ZeroTier
+ 新增多套主题
+ SMARTDNS LUCI缺陷修正
+ UPNP 升级至2.1.20191006
+ Mount.CIFS升级至6.10
+ PSW升级
+ 移除了影响docker自动创建防火墙规则的软件包

### v2020.03.19

+ 增加了IPSec 方案，便于苹果、安卓手机连入家庭网络
+ 内核版小版本升级，必备软件缺陷修正
+ 按大家要求增补了软件包，adbyebye+等

### v2020.03.21

+ 基于OpenWrt（LEDE）R2020.3.19
+ docker-ce升级至19.03.8
+ 初步解决了Docker-ce启动不自动创建iptables规则，导致使用bridge模式容器无法上网的问题
+ 增加了Aria2下载工具（全能下载工具，HTTP，BT，磁力链等等，路由挂载NAS后可实现远程下载到NAS）
+ 应大家要求以软件包形式提供了qBittorrent、frpc、frps、zerotier等等软件
+ Dropbear升级至2019.78-1

### v2020.03.16

+ 基于OpenWrt（LEDE）R2020.3.11
+ 提供恶意网站过滤+国内域名加速解析+ 抗污染 + 速度优选 方案，可与PSW无缝集成