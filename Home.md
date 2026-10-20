![](https://github.com/xiaoqingfengATGH/HomeLede/wiki/Wiki_Logo.png)

> #### 一款适合家庭使用，稳定，可靠，简单易用的软路由固件。![visits since 2024.07.23](https://views.whatilearened.today/views/github/xiaoqingfengATGH/deplives.svg)

HomeLede是一款面向家庭使用场景设计，稳定，可靠，简单易用的软路由固件。HomeLede基于Openwrt构建，吸收社区中众多开源作者的作品，同时自行维护一系列应用以及解决方案，并将它们整合后一同应用于固件中。欢迎认同固件理念，并且喜欢软路由的发烧友，爱好者加入，一同打造最好的家用路由固件。

## 功能设计
固件功能根据以下几个场景设计：
+ 便利接入——手机等移动设备、电脑便利接入家庭网络
+ 快捷共享——与家庭网络共享文件及快速传输，路由远程下载
+ 管控无忧——远程开启、关闭家庭设备
+ 无界访问——抗污染，全球访问

## 固件内置功能
+ 支持UPnP（为BT、EMULE，家用摄像头、XBOX、PS4提供支持）
+ 支持CIFS文件共享协议（路由直接挂载NAS、Samba、Windows文件夹，通过cifs.mount实现，提供图形化挂载工具）
+ 提供私有软件服务器，实现软件全自动安装
+ 支持自动挂载空闲分区、U盘以及自动向局域网内部共享（通过Samba实现）
+ 支持单线/多线并发多拨（提升上行带宽，提高从因特网获取家庭文件速度）
+ 支持多拨负载均衡
+ 内置综合DNS解决方案：去广告+国内域名加速解析+ 抗污染 + 速度优选 与PSW2无缝集成
+ 支持DDNS（可以通过域名随时获得家庭路由器IP）
+ 支持SSH远程访问（从因特网连接路由器，传输文件，任意访问内网，端口转发等等）
+ 原创HomeRedirect端口转发解决方案，支持IPv4、IPv6，TCP/UDP协议转发，Docker环境下支持NAT回环
+ 原创HomeConnect 家庭VPN解决方案（基于L2TP over IPSec）实现PC、手机可无需安装额外软件连入家庭局域网
+ 支持远程唤醒（WOL，从因特网连入路由器启动家中电脑）
+ 支持定时唤醒（Time WOL，定时启动家庭设备，配合自动关机实现定时运行）
+ 支持全功能Docker，可自由扩展功能（可安装目前还没有移植到OpenWrt上的软件）
+ 支持SFTP（可通过常见SSH客户端随意向路由传输文件，而不需要通过Web界面）
+ 预置OpenVMTools（优化在虚拟化环境中运行速度）
+ 支持网络访问管控（基于MAC黑白名单，按访问网站地址，按时间段控制）
+ 提供Aria2下载工具（远程或者本地下载普通链接，磁力链，BT等全部主流格式，挂载NAS后可直接下载到NAS）
+ 提供暗黑风格的原创主题infinityfreedom及infinityfreedom-ng

## HomePublish：家庭服务直连发布

把家里的 NAS、相册、网站或一台 SSH 主机通过选定端口发布到外网，支持 IPv4、IPv6，以及 HTTPS／HTTP／SSH 同端口复用。需要家庭入口具备相应的公网访问条件，不是绕过运营商大内网的中继服务。

- [HomePublish 使用手册与场景说明](https://github.com/xiaoqingfengATGH/HomeLede/wiki/HomePublish-家庭服务直连发布)
- [主路由配置：发布第一个家庭服务](https://github.com/xiaoqingfengATGH/HomeLede/wiki/HomePublish-主路由配置)
- [从路由与旁路由配置：光猫、主路由和 Homelede 怎样接](https://github.com/xiaoqingfengATGH/HomeLede/wiki/HomePublish-从路由与旁路由配置)
- [日常管理与故障排查](https://github.com/xiaoqingfengATGH/HomeLede/wiki/HomePublish-日常管理与故障排查)

## 固件最新版本 
[v2026.10.18](https://github.com/xiaoqingfengATGH/HomeLede/wiki/HomeLede%E7%89%88%E6%9C%AC%E5%8F%91%E5%B8%83)

## 获取版本

v2026.10.18 百度网盘：[下载固件](https://pan.baidu.com/s/1I3wE4ZMiYBhaQaLeFblbsA?pwd=xd35)，提取码：`xd35`

[版本发布地址合集](https://github.com/xiaoqingfengATGH/HomeLede/wiki/HomeLede%E7%89%88%E6%9C%AC%E5%8F%91%E5%B8%83)