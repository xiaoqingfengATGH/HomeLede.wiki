2024版本开始，私有软件源服务器做了更新，配置更简单，以下为使用说明。

<img width="1181" alt="!私有软件源服务器使用方法" src="https://github.com/user-attachments/assets/2125bd70-eb27-4067-82df-8ae644e48bf6">

自定义软件源的填写位置，及操作，见下图：

![531931949](https://github.com/user-attachments/assets/505fa7ae-cbf9-46bd-8ed3-1468ef741271)

**注意：123网盘中软件包是压缩包，下载后需要解压，解压后保证目录结构如下即可。**

目录名 软件包，进入后子目录如下：

<img height="600" alt="!私有软件源服务器使用方法" src="https://github.com/user-attachments/assets/1ca73f92-fe77-4ca8-875b-e3e12a39553e">

注意：不要解压成双层的，比如 软件包/软件包/， “软件包”目录有两层将无法运行。

安装软件技巧，请参考： [安装软件示例](https://github.com/xiaoqingfengATGH/HomeLede/wiki/HomeLede-%E5%BC%80%E7%AE%B1-%E5%9F%BA%E7%A1%80%E6%93%8D%E4%BD%9C-%E5%AE%89%E8%A3%85%E8%BD%AF%E4%BB%B6-%E9%80%9A%E8%BF%87%E7%A7%81%E6%9C%89%E8%BD%AF%E4%BB%B6%E6%BA%90%E6%9C%8D%E5%8A%A1%E5%99%A8#%E5%AE%9E%E6%93%8D%E4%BB%8E%E7%A7%81%E6%9C%89%E8%BD%AF%E4%BB%B6%E6%BA%90%E6%9C%8D%E5%8A%A1%E5%99%A8%E5%AE%89%E8%A3%85%E8%BD%AF%E4%BB%B6)


#### 以下为临时公网软件源，不保证长期可用。

```
src/gz homelede_base http://81.70.43.112:8080/homelede/base
src/gz homelede_lienolPkgs http://81.70.43.112:8080/homelede/lienolPkgs
src/gz homelede_luci http://81.70.43.112:8080/homelede/luci
src/gz homelede_pw1 http://81.70.43.112:8080/homelede/pw1
src/gz homelede_pw2luci http://81.70.43.112:8080/homelede/pw2luci
src/gz homelede_homeclash http://81.70.43.112:8080/homelede/homeclash
src/gz homelede_infinityfreedom http://81.70.43.112:8080/homelede/infinityfreedom
src/gz homelede_packages http://81.70.43.112:8080/homelede/packages
src/gz homelede_tinyworld http://81.70.43.112:8080/homelede/tinyworld
src/gz homelede_infinityfreedomng http://81.70.43.112:8080/homelede/infinityfreedomng
src/gz homelede_pwPkgs http://81.70.43.112:8080/homelede/pwPkgs
src/gz homelede_telephony http://81.70.43.112:8080/homelede/telephony
src/gz homelede_xiaoqingfeng http://81.70.43.112:8080/homelede/xiaoqingfeng
src/gz homelede_routing http://81.70.43.112:8080/homelede/routing
```