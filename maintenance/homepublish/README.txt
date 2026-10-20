HomePublish 文档维护资料
======================
入口：仓库根目录 HomePublish-文档维护与素材索引.md。

来源：feeds-xiaoqingfeng 的 docs/homepublish-user-wiki 工作树 docs/wiki/homepublish。
本目录不是 feeds 产品代码，也不要求将文档工作树合并到 feeds 主线。

保留：最终 V6 五张 SVG、七张截图的来源及哈希清单、逐项迁移清单。
重写：离线构建工具改为读取 Wiki 根目录四篇正式正文，避免双源漂移。
复用：现有 images/homepublish 下七张截图与五张拓扑 PNG，与源文件逐字节比对一致。
排除：四篇已替代的草稿、早期拓扑草稿、V1～V5 图稿、组合 HTML 衍生预览、伪装成 .py 的 SVG 片段。

原截图采用 luminousblue-light 配色，来自已安装产品页面，域名和后端地址已模糊。
截图设备使用 LAN 入站，不能当作主路由 WAN 场景的实机证据。
历史核验包含图片、离线页面与阅读交互，不包含独立公网访问验收。
此处仅提炼历史记录中的来源和边界，不沿用其过时的 ZIP 条目及链接计数。

migration-inventory.json 覆盖原素材目录全部 80 个文件；SHA-256 对应整理时的源文件。
screenshots.json 内 file 字段保留原始相对路径 images/xxx.png，实际资产位于 ../../images/homepublish/screenshots/。
生成的 HTML/ZIP 应写到仓库外，不进入 Git。SVG 可编辑，但当前不提供参数化图稿生成器。

所有文件按可公开资料处理；子目录不代表 GitHub Wiki 隐藏或访问控制。
本次未删除或更改原工作树文件；排除仅表示不迁入 Wiki，不表示从磁盘删除。
