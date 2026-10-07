> **版本适用说明（历史文档）**：本页关于 HomeLede 内置复合 DNS、AdGuardHome 去广告及其配置操作的内容，仅适用于 **HomeLede 2024 及之前版本**。当前版本已不再采用旧版复合 DNS 方案，也不再预置去广告服务。以下正文、截图、端口和 AdGuardHome 账号信息保留供旧版用户参考，不代表当前版本的默认配置；新版用户请勿直接照搬。

固件仍旧保持之前4级DNS设计，实现去广告+分流解析+国内外速度优选，可无需配置直接使用。引入Clash后，仍可与4级DNS方案无缝集成。依旧保持去广告+分流解析+国内外速度优选的能力。关闭后，自动恢复为默认方案。
固件默认DNS方案如下:
![](https://raw.githubusercontent.com/wiki/xiaoqingfengATGH/HomeLede/DNS/1Default.png)
DNS解析示意图：
![](https://raw.githubusercontent.com/wiki/xiaoqingfengATGH/HomeLede/DNS/2DNSResolutionProcess.png)
当打开Clash时，DNS方案如下：
![](https://raw.githubusercontent.com/wiki/xiaoqingfengATGH/HomeLede/DNS/3DNSwithClash.png)