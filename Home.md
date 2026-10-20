![](https://github.com/xiaoqingfengATGH/HomeLede/wiki/Wiki_Logo.png)

> #### 一款适合家庭使用，稳定，可靠，简单易用的软路由固件。![visits since 2024.07.23](https://views.whatilearened.today/views/github/xiaoqingfengATGH/deplives.svg)

HomeLede 是一款面向家庭使用场景设计，稳定、可靠、简单易用的软路由固件。HomeLede 基于 OpenWrt 构建，吸收社区中众多开源作者的作品，同时自行维护一系列应用与解决方案，将家庭上网、文件共享、远程接入和设备管理整合到一起。欢迎认同固件理念、喜欢软路由的发烧友和爱好者加入，一同打造好用的家用路由固件。

## 功能设计
固件功能根据以下几个场景设计：
+ 便利接入——让手机、电脑在外面也能安全连接家庭网络，或按需访问家中的服务。
+ 快捷共享——在家庭网络中共享文件、挂载 NAS，并让路由器承担下载任务。
+ 管控无忧——查看路由器运行状态，管理联网设备，远程或定时唤醒家中电脑。
+ 无界访问——结合网络分流与 DNS 配置，满足家庭不同设备的上网需求。

## 固件内置功能

以下介绍 HomeLede 2026 当前标准 x86_64 构建的主要组件。内置不等于全部默认开启；涉及外网访问的功能，需要根据家庭宽带条件和实际用途完成配置。

### 家庭上网与网络管理

+ 内置 **Passwall2** 及相关协议核心，提供网络分流配置；DNS 配合分流需求设置。2026 版本不再沿用旧版复合 DNS 去广告方案，也不预置 AdGuardHome 去广告服务。
+ 支持 IPv4、IPv6，以及通过 **mwan3、syncdial** 配置多线路、多拨与负载均衡；能否多拨、是否增加带宽，取决于运营商线路和账号条件。
+ 支持 **UPnP**，便于有需要的下载、游戏和家用设备申请端口映射；使用范围由用户配置，不能绕过运营商大内网限制。
+ 提供网络访问管控，可按设备、时间段和访问目标配置规则。

### 远程回家与服务发布

+ 原创 **[HomeVPN 家庭 VPN](https://github.com/xiaoqingfengATGH/HomeLede/wiki/玩转HomeLede-HomeVPN回家)**，基于 strongSwan IKEv2，适合让手机、电脑接回家庭网络，访问 NAS、打印机等设备；需要可从外网访问的家庭入口。
+ 原创 **[HomePublish 家庭服务直连发布](https://github.com/xiaoqingfengATGH/HomeLede/wiki/HomePublish-家庭服务直连发布)**，把选定的家庭网站、NAS 页面或 SSH 主机发布到外网。支持 IPv4、IPv6，以及 HTTPS／HTTP／SSH 同端口复用；入口端口可配置，需要相应的公网地址、路由和端口放行条件。
+ 原创 **[HomeTunnel 内网穿透](https://github.com/xiaoqingfengATGH/HomeLede/wiki/玩转HomeLede-HomeTunnel内网穿透)**，基于 Cloudflare Tunnel，通过路由器主动建立的出站隧道发布服务，无需家庭公网 IP 或开放入站端口；需要 Cloudflare 账号、托管域名及相应配置。
+ 原创 **[HomeRedirect 端口转发](https://github.com/xiaoqingfengATGH/HomeLede/wiki/玩转HomeLede-端口转发)**，提供 IPv4、IPv6 的 TCP／UDP 转发配置，适合明确知道目标地址和端口的使用场景。
+ 内置 **ddns-go**，自动检测地址并更新域名记录；内置 **HomeACME**，用于申请和续期证书。域名更新或证书签发成功，不代表家庭服务已经能从外网访问。
+ 支持 **SSH、SFTP** 和网页终端，便于维护路由器、传输文件。远程管理应通过受控入口接入，不建议直接开放管理页面。

### 文件共享与下载

+ 支持通过 **CIFS 挂载**访问 NAS、Samba 和 Windows 共享文件夹，提供图形化配置。
+ 支持磁盘、分区和自动挂载管理，以及 **Samba 文件共享**，便于在家庭网络中访问路由器挂载的存储。
+ 内置 **Aria2 与 AriaNg**，用于普通链接、磁力链接和 BT 等下载任务；下载目录可按实际存储和权限配置。
+ 提供文件管理工具，方便在网页中查看和整理路由器上的文件。

### 设备管理与功能扩展

+ 原创 **HomeStatus 状态驾驶舱**，集中查看路由器运行情况。
+ 支持 **WOL 远程唤醒、定时唤醒**，便于按需启动家中电脑。
+ 内置 **Docker 与容器管理界面**，可根据硬件资源和存储条件扩展服务。
+ 预置 **open-vm-tools**，便于在 VMware 等适用虚拟化环境中管理虚拟机。
+ 提供磁盘管理、分区扩容、运行监测和消息推送等工具。
+ 提供原创 **infinityfreedom-ng 主题**，统一管理界面的布局与配色。

> Wiki 中仍保留旧版本教程，尤其是旧版 DNS、去广告和 HomeConnect 的说明，请先确认文章适用版本。新用户可先阅读[开箱手册](https://github.com/xiaoqingfengATGH/HomeLede/wiki/HomeLede-开箱手册)，再按需要进入相应组件教程；具体选项以当前固件界面为准。

## 固件最新版本 
[v2026.10.18](https://github.com/xiaoqingfengATGH/HomeLede/wiki/HomeLede%E7%89%88%E6%9C%AC%E5%8F%91%E5%B8%83)

## 获取版本

v2026.10.18 百度网盘：[下载固件](https://pan.baidu.com/s/1I3wE4ZMiYBhaQaLeFblbsA?pwd=xd35)，提取码：`xd35`

[版本发布地址合集](https://github.com/xiaoqingfengATGH/HomeLede/wiki/HomeLede%E7%89%88%E6%9C%AC%E5%8F%91%E5%B8%83)