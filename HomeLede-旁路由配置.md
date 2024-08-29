使用场景：

1. 主路由负责拨号上网，使用ISP默认配置，包含DNS。家庭大部分设备走主路由，使用ISP默认网络。
2. HomeLede做旁路由，负责分流上网，包含DNS分流及PSW2等。少部分需要分流的设备，使用旁路由作为网关，实现分流。

此场景下：

UPNP，端口转发 将由主路由负责，分流上网由HomeLede旁路由负责。

旁路由只使用LAN，不使用WAN。旁路由使用与主路由相同的IP地址段。

本例中，主路由为192.168.1.1，HomeLede旁路由使用192.168.1.2。一个LAN只能开启一个DHCP服务，本例中假设开启主路由的DHCP，旁路由关闭DHCP。

以下为配置方法：

1. 网络 -> 接口 中删除WAN，只保留LAN。

完毕后点击右下角 “保存&应用”

![image](https://github.com/user-attachments/assets/c5c53958-4116-4665-a44d-41172ebf2f04)

2. 点击上方的LAN，配置LAN的IP地址。

IPv4地址：配置为旁路由地址，与主路由同网段，本例中192.168.1.2

IPv4网关：配置为主路由地址，本例中192.168.1.1

使用自定义的DNS服务器：设置为主路由的IP，本例中192.168.1.1

最下方DHCP服务器，本例中旁路由关闭，因此选中“不在此接口提供 DHCP 服务”

完毕后点击右下角 “保存&应用”

![image](https://github.com/user-attachments/assets/7f889456-4278-4625-b3a8-fe64a404b85c)

3. 完毕后，重启旁路由。

4. 在需要分流上网的设备上，配置旁路由为网关和DNS

![image](https://github.com/user-attachments/assets/9201f605-d20e-4c72-99e3-4d474c81b7c2)

5. 如果需要限制访问旁路由的设备，可以使用“管控”->“访问限制”。

![image](https://github.com/user-attachments/assets/f265bd5b-927e-43ab-a95e-5528d507df61)

6. 关于DHCP。如果希望实现给不同的设备不同的网关及DNS，实现需要分流设备自动指向旁路由，无需分流设备指向主路由的效果，有如下办法：

如果主路由也是OpenWrt，可以在主路由上增加配置，实现给不同MAC地址分配不同的网关和DNS。

如果主路由不是OpenWrt，可以关闭主路由DHCP，开启HomeLede旁路由的LAN的DHCP，增加DHCP配置，实现给不同MAC地址分配不同的网关和DNS。

注意：

一个网段中只能有一个DHCP服务，请确认只开启了一个。

苹果设备具备随机MAC地址功能，可能导致DHCP配置失效，可以在苹果设备中将家庭局域网的随机MAC地址功能关掉。