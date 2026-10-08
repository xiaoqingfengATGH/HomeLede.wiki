> **版本声明**：本文适用于 **HomeLede 2024 版及更早版本**。HomeLede 2026 版本起使用新的 HomeVPN 方案（基于 strongSwan IKEv2 + EAP-MSCHAPv2），请参阅《[HomeVPN IKEv2 回家](https://github.com/xiaoqingfengATGH/HomeLede/wiki/%E7%8E%A9%E8%BD%ACHomeLede-HomeVPN%E5%9B%9E%E5%AE%B6)》。

HomeConnect 是为HomeLede固件定制的、简单易用的VPN Server（基于softethervpn5）。HomeConnect提供L2TP over IPSec服务，0配置，开箱即用。可使用ios、android、mac、windows内置VPN客户端直接连接。



HomeConnect 自2021.02.22日起随HomeLede固件发布。

![](https://github.com/xiaoqingfengATGH/HomeLede/wiki/homeconnect/0001.jpg)

#### 使用说明：

在VPN菜单下找到Home Connect，默认关闭状态。

勾选“已启用”，点击右下角“保存&应用”启动。

当HomeConnect处于运行中状态后，会出现“接入设置”菜单（参考上图）。

在接入设置中，可以修改IPSec预共享秘钥，修改完毕后，点击右侧“保存秘钥”生效。

在下方用户列表中，添加通过VPN连入路由器的用户。

HomeConnect默认预共享秘钥为homelede

默认用户为homelede密码homelede。

**正式使用时，请改掉默认配置，以保证安全。**

#### 接入说明：

L2TP over IPSec协议被全部主流操作系统支持，包括PC及手机端。

- Windows10，添加VPN连接，类型选择“使用预共享秘钥的L2TP/IPSec”。
- 苹果手机，添加VPN配置，类型选择L2TP，秘钥处填写HomeConnect的预共享秘钥。
- 安卓手机，添加VPN，类型选择“L2TP/IPSec PSK”。
- Mac可参考上述配置。
- Windows11 配置同Windows10，如果无法连接，请参考[解决方案](https://github.com/xiaoqingfengATGH/HomeLede/wiki/%E5%85%B3%E4%BA%8EWindows11-%E6%97%A0%E6%B3%95%E4%BD%BF%E7%94%A8HomeConnect%E8%BF%9E%E6%8E%A5%E7%9A%84%E8%A7%A3%E5%86%B3%E6%96%B9%E6%A1%88)

##### 其他提示:

- Home Connect 的L2TP over IPSec需要500,1701,4500三个端口的UDP协议才可以工作。
- Home Connect底层基于Softethervpn，高级用户可以使用Softethervpn客户端连接后配置。如修改内置网桥，虚拟Hub设置，可能导致Home Connect管理界面失效。
- 请不要与固件之前版本自带的IPSec VPN服务器一起使用。（端口冲突）