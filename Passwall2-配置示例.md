![491274711](https://github.com/user-attachments/assets/443351ca-df4a-4f45-947a-320222dea4b9)

Passwall2 分流核心是基于geosite.dat及geoip.dat

请更新后使用，并一段时间更新一次，更新方法及位置：

![1386409676](https://github.com/user-attachments/assets/9a159e47-cd7f-4cac-8707-43bd53428b6b)

## 新建规则的方法

passwall1中有个内置规则叫做GFWList，passwall2中没有内置，现在演示如何自行建立：

（1）找到“规则管理”页面，最下方输入新建规则名字：GFWList 随后点击“添加”

![image](https://github.com/user-attachments/assets/a8af5871-404b-42ce-b4fd-6515647fac08)

（2）规则页面，域名处填写`geosite:gfw`，随后在页面右下角点击“保存&应用”

![image](https://github.com/user-attachments/assets/5f4e86f7-8d59-4e5c-a352-c1948f6dc8fd)

（3）回到首页，规则处出现新建的GFWList，可以为其配置分流节点。如果想仅仅分流GFWList，则可其他规则全部选择直连。

![image](https://github.com/user-attachments/assets/7f9314ad-af33-42f6-8c06-09ec3144ae9c)
