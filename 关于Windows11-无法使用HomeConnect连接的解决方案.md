## 现象
HomeConnect在苹果手机、Mac系统上可以正常连接，换到Windows11，设置完毕后，总是无法完成连接。

## 原因

Windows11 不支持与位于 NAT 设备后面的服务器的 Internet 协议安全 (IPsec) 网络地址转换 (NAT) 穿越 (NAT-T) 安全关联。如果虚拟专用网络 (VPN) 服务器位于 NAT 设备后面，则 VPN 客户端计算机无法与 VPN 服务器建立第 2 层隧道协议 (L2TP)/IPsec 连接。

有兴趣可以查看解决方案微软原文：
`https://learn.microsoft.com/en-US/troubleshoot/windows-server/networking/configure-l2tp-ipsec-server-behind-nat-t-device`

## 解决方法

需要修改注册表，添加AssumeUDPEncapsulationContextOnSendRule注册表项，具体如下：
1. 打开注册表编辑器，快捷键 win + x，然后点击运行，输入regedit（请使用管理员权限启动）
2. 找到注册表项：HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\PolicyAgent，检查是否有AssumeUDPEncapsulationContextOnSendRule，如果有，则编辑，设置值为2;如果没有，则创建一个，右键选择 新建> DWORD（32 位）值，名称为AssumeUDPEncapsulationContextOnSendRule，然后编辑，同样设置值为2。
3. 打开“控制面板”>“网络和Internet>网络连接”>，找到VPN连接，右键打开属性。切换到“安全”选项卡，下方选中"允许使用这些协议（P）"，将下面所有协议都勾选上。
4. 重启电脑
5. 重新连接VPN，这时候一般都能正常连接了。如果还不能连接，可以尝试后面的操作。

### 如果上述仍旧无效，进一步设置
1. 找到注册表HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\RasMan\Parameters，新建ProhibitIPSec,并设置值为0
2. 打开"计算机管理">"服务和应用程序">"服务"，找到"IPsec Policy Agent"，将启动类型设置为手动(如已经为手动则跳过此步骤)
3. 重启电脑
4. 重新连接VPN

***

** 以上方案 Windows 11 22H2 版本，使用 L2TP/IPSec 预共享密钥，连接HomeConnect成功。  @ 2023.1.8**