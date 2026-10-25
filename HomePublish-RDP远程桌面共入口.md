# HomePublish：RDP 远程桌面共入口

[返回手册首页](https://github.com/xiaoqingfengATGH/HomeLede/wiki/HomePublish-家庭服务直连发布) · [主路由篇](https://github.com/xiaoqingfengATGH/HomeLede/wiki/HomePublish-主路由配置) · [日常管理与排障](https://github.com/xiaoqingfengATGH/HomeLede/wiki/HomePublish-日常管理与故障排查)

## 1. 功能说明

本版本的 HomePublish 可以把一台内网 Windows 主机的 RDP 服务加入**共享入口**。RDP 客户端连接 HomePublish 的入口地址和端口后，HomePublish 识别 RDP 握手并转发到指定后端；HTTPS、HTTP、SSH 和 RDP 可以复用同一个 TCP 入口。

RDP 规则有以下边界：

- 全局最多一条 RDP 远程桌面共入口规则，**停用的规则也计数**。
- 后端端口通常填写 `3389`；如果 Windows 主机修改过 RDP 监听端口，填写实际端口。
- 只转发 RDP **TCP** 流量，不转发 RDP UDP；不要把 UDP 加速是否可用当作本功能验收条件。
- 不需要域名、入口证书或 HomePublish 证书选择。RDP 的加密、证书和身份验证由后端 Windows/RDP 服务及客户端协商负责。
- 共享入口端口必须和设置页的入口端口一致；不要为 RDP 另填一个“域名”来区分多台主机。

## 2. 配置步骤

1. 先确认 HomePublish 所在路由器可以访问 Windows 主机的实际 RDP 地址和端口，并为主机配置固定地址或 DHCP 静态租约。
2. 打开 **服务 → HomePublish → 服务 → 添加**。
3. 在“基本设置”中填写名称，例如“办公电脑 RDP”；“接入方式”选择 **RDP 远程桌面共入口**。

![RDP 基本设置与接入方式说明](https://raw.githubusercontent.com/wiki/xiaoqingfengATGH/HomeLede/images/homepublish/screenshots/09-rdp-basic.png)

*图 1：新版 HomePublish 的 RDP 接入方式。截图中的名称是脱敏示例，不是固定配置。*

4. 切换到“后端设置”，填写 Windows 主机的**裸 IP 或主机名**，不要填写 `rdp://`、路径或端口；后端端口填写实际 RDP TCP 端口，默认是 `3389`。

![RDP 后端地址与端口](https://raw.githubusercontent.com/wiki/xiaoqingfengATGH/HomeLede/images/homepublish/screenshots/08-rdp-backend.png)

*图 2：RDP 后端设置示例。截图中的 `192.168.10.30:3389` 仅用于说明字段格式。*

5. 点击对话框“填写完毕”，回到服务列表后先点击页面底部的 **仅保存**。
6. 检查设置页的共享入口端口、地址族、监听范围和入站区域，再回到概览测试已保存后端。
7. 确认无误后，使用 **保存并应用**，或在概览明确启用发布总开关。不要把“填写完毕”当成已经写入设备或已经启动服务。

## 3. 客户端连接

Windows“远程桌面连接”（`mstsc.exe`）中填写：

```text
计算机：公网入口地址:共享入口端口
```

例如共享入口为 `8443` 时：

```text
rdp.example.com:8443
```

也可以在命令行启动：

```powershell
mstsc /v:rdp.example.com:8443
```

这里的端口是 HomePublish 的共享入口端口，不一定是后端的 `3389`。如果 HomePublish 位于从路由或旁路由后面，还必须在上游路由器配置到 HomePublish 的 TCP 端口转发；IPv6 则需确认上游路由和入站防火墙允许该 TCP 端口。

## 4. 安全与排障

- 先在家庭网络内用 `Windows主机地址:3389` 验证 RDP 服务和账号，再测试公网入口。公网入口成功不能替代后端账号权限验证。
- 外部连接超时：依次检查公网地址、共享入口端口、上游转发、HomePublish 入站区域和发布总开关；不要先改证书。
- 连接被拒绝：检查 Windows RDP 是否启用、实际监听端口是否为 `3389`、Windows 防火墙是否允许 TCP，以及 HomePublish 后端地址是否可达。
- 如果网页和 SSH 能通过共享入口访问而 RDP 失败，检查 RDP 客户端是否连接到了共享入口端口，并确认没有配置第二条 RDP 规则；停用规则也会触发“一条 RDP”限制。
- RDP UDP 不属于本版本 HomePublish 的转发范围。需要 UDP 相关能力时，应使用合适的 VPN 或其他明确支持该协议的方案，不要把 RDP 规则改成独立 TCP 转发后宣称 UDP 已支持。
- 只开放必要的入口，启用强密码、网络级别身份验证（NLA）和及时更新；不建议把路由器管理面板或整段内网直接暴露到公网。