# HomePublish 文档维护与素材索引

此页面向手册维护者。用户阅读入口为 [HomePublish 家庭服务直连发布](HomePublish-家庭服务直连发布)。

## 正式来源与目录

| 内容 | 正式位置 | 维护规则 |
|---|---|---|
| 入门与场景说明 | [家庭服务直连发布](HomePublish-家庭服务直连发布) | 直接维护 Wiki 正文，不维护第二份 Markdown 草稿 |
| 主路由步骤 | [主路由配置](HomePublish-主路由配置) | 修改后核对实际界面及入站区域 |
| 上游路由与旁路由 | [从路由与旁路由配置](HomePublish-从路由与旁路由配置) | 区分 IPv4 转发与 IPv6 路由放行 |
| 日常管理 | [日常管理与故障排查](HomePublish-日常管理与故障排查) | 说明验证边界，不把运行状态当作公网验收 |
| RDP 远程桌面 | [RDP 远程桌面共入口](HomePublish-RDP远程桌面共入口) | 说明共享入口、后端 TCP 3389、客户端连接和边界 |
| 实机截图 | `images/homepublish/screenshots/` | 9 张已脱敏 PNG；不重复存入维护目录 |
| 正式拓扑图片 | `images/homepublish/topology/` | 5 张最终版 PNG，已用于正文 |
| 拓扑可编辑源 | `maintenance/homepublish/topology-source/` | 5 张对应 SVG，保留可编辑矢量结构；更改后同步导出 PNG |
| 截图来源清单 | `maintenance/homepublish/screenshots.json` | 包含尺寸、SHA-256、配色、脱敏说明；其中 `images/文件名` 对应正式截图目录中的同名文件 |
| 离线构建工具 | `maintenance/homepublish/build_manual.py` | 从上述五个正式页面读取正文，图片内嵌，不再维护一套草稿 |
| 整理逐项清单 | `maintenance/homepublish/migration-inventory.json` | 原 worktree 中 80 个文件的用途、取舍及源文件 SHA-256 |
| 整理说明 | `maintenance/homepublish/README.txt` | 来源、取舍原因、核验方式和公开边界 |

维护目录不是保密目录；文件随 Wiki 仓库公开。GitHub 的 Wiki 页面列表和子目录呈现不作为隐藏机制，所有维护资料都按可公开内容处理。通过 Git 获取完整资料：

```sh
git clone https://github.com/xiaoqingfengATGH/HomeLede.wiki.git
cd HomeLede.wiki
```

## 生成离线手册

安装 Python 依赖 `Markdown`、`Pillow` 后，在仓库根目录运行（输出目录选择仓库以外的路径）：

```sh
python maintenance/homepublish/build_manual.py /path/to/output
```

生成单文件 HTML、含正式 Markdown 与图片的 ZIP、核验 JSON。HTML 图片全部内嵌；ZIP 中 Markdown 保留线上正式页面的链接，不宣称它是相对链接版 Markdown 手册。生成包不提交，避免重复存储与正文版本漂移。

## 为什么不迁移所有旧文件？

- 原草稿四篇已由发布后的正式 Wiki 页面取代，且正式页面有后续修订，不能反向覆盖。
- `diagrams/` 和 V2～V5 是迭代图稿；保留最终 V6 的 SVG 与现有正式 PNG 即可。
- 各版本的组合 HTML 是图稿预览衍生物，可从 SVG 重新制作，无需全部长期保存。
- 旧 `04-network-paths.md` 依赖早期三张图，是已替代的拓扑草稿，不作为第五篇正式手册。
- 多个 `build_diagrams.py` 实际内容是 SVG 片段而非 Python，排除，避免被误当作可执行工具。
- 旧 `build_manual.py` 依赖草稿布局，改为读取正式 Wiki 页面的构建工具。
- 旧核验记录混合了早期构建数字和本地操作过程，原文不搬入公开仓库；保留其有效来源及验证边界说明。
- feeds 仓库中的需求登记不属于 Wiki 源素材，不迁移为第二套需求台账。

## 更新检查

1. 正文是唯一事实来源；截图和图稿变更后检查对应段落。
2. 截图必须脱敏，保留场景说明；不得保存登录凭据、设备真实域名或内网运维入口。
3. SVG 和正式 PNG 成对维护；当前没有可信的参数化拓扑生成脚本，不把保留 SVG 宣称为完整自动重建能力。
4. 运行离线构建、检查图片引用与 ZIP CRC，并执行 `git diff --check`。
5. 文档构建通过只说明文档自洽，不证明公网可达或产品功能通过实机端到端验证。

本次整理不合并 feeds 主线、不修改产品代码、不删除原 worktree。原目录后续清理应作为独立步骤处理。
