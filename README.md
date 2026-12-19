# my-obsidian-template

一套按用途整理的 Obsidian 空白库。先判断笔记服务谁，再决定它放在哪。
所有示例都围绕一座虚构图书馆。

## 第一次使用

1. 用 GitHub 的 Use this template 创建自己的私有仓库。
2. 克隆仓库。需要插件时，先按下方说明安装。再用 Obsidian 打开仓库根目录。
3. 打开 [Homepage](Homepage.md)。先读 [新笔记从哪里来，到哪里去](Appendix/folders.md)。
4. 在 0-Draft 中新建一页。用「插入模板」选择 Note。
5. 试着把它移到具体主题。检查链接，更新日期。

核心模板和日记可直接使用。普通新建跟随当前文件夹。
想让所有普通新笔记进入收件箱，可在「文件与链接」中调整。
将「新建笔记的默认位置」设为指定文件夹，选择 `0-Draft`。

## 按需启用

- [标签规则](Appendix/tag.md) 和 [助手说明](CLAUDE.md) 约定同一套写法。
- [插件配置说明](Appendix/Plugins.md) 介绍默认设置和外部工具。
- [本地检索](Appendix/Workflows/Vault%20Retrieval.md) 介绍关键词和语义搜索。
- 示例项目在 `3-Projects/Catalog`。
- 论文用 [ZoteroTemplate](Templates/ZoteroTemplate.md)。在 Zotero Integration 中运行 Zotero Import。

## 社区插件安装

模板保留 24 个插件的启用清单和 19 份初始设置。插件程序由各自的发布者提供。
只用核心功能时可跳过安装，保持受限模式。

关闭 Obsidian，在仓库根目录运行以下命令。需要 Python 3.10+ 和已登录的 [GitHub CLI](https://cli.github.com/)。

```bash
# 安装全部插件
python3 scripts/install-plugins.py --all

# 或只安装指定插件
python3 scripts/install-plugins.py quickadd dataview
```

脚本从下表链接的 GitHub Releases 下载文件。
它会核对插件 ID、版本和 [SHA-256 校验值](scripts/plugins.json)。
脚本保留现有设置。遇到不同版本时，它会跳过并报告冲突。
也可以在 Obsidian 社区插件商店手动安装。商店版本可能不同。
Components 请使用表中的作者发布页，避免装到同名插件。

首次打开时，审查插件和设置后再信任仓库。请在社区插件设置中确认启用项。
Dataview 配置允许 JavaScript，导入陌生笔记前请检查代码。
Zotero、Pandoc 等外部程序需要单独安装。

### 插件列表

| 插件及官方发布页 | 插件 ID | 固定版本 | 用途 |
| --- | --- | --- | --- |
| [Admonition](https://github.com/ebullient/obsidian-admonition/releases/tag/12.0.5) | `obsidian-admonition` | 12.0.5 | 提示框 |
| [Dataview](https://github.com/blacksmithgu/obsidian-dataview/releases/tag/0.5.68) | `dataview` | 0.5.68 | 笔记查询 |
| [Templater](https://github.com/silentvoid13/Templater/releases/tag/2.25.0) | `templater-obsidian` | 2.25.0 | 动态模板 |
| [Recent Files](https://github.com/tgrosinger/recent-files-obsidian/releases/tag/1.7.10) | `recent-files-obsidian` | 1.7.10 | 最近打开的笔记 |
| [QuickAdd](https://github.com/chhoumann/quickadd/releases/tag/2.24.2) | `quickadd` | 2.24.2 | 快速记录和笔记分流 |
| [Zotero Integration](https://github.com/community-archive/obsidian-zotero-integration/releases/tag/3.2.1) | `obsidian-zotero-desktop-connector` | 3.2.1 | 导入文献和批注 |
| [Better Command Palette](https://github.com/alexbieg/obsidian-better-command-palette/releases/tag/0.17.1) | `obsidian-better-command-palette` | 0.17.1 | 命令面板 |
| [Shell commands](https://github.com/taitava/obsidian-shellcommands/releases/tag/0.23.0) | `obsidian-shellcommands` | 0.23.0 | 调用本地命令 |
| [Folder notes](https://github.com/lostpaul/obsidian-folder-notes/releases/tag/1.8.26) | `folder-notes` | 1.8.26 | 文件夹主页 |
| [Image Context Menus](https://github.com/NomarCub/obsidian-copy-url-in-preview/releases/tag/1.13.0) | `copy-url-in-preview` | 1.13.0 | 图片右键菜单 |
| [Style Settings](https://github.com/community-archive/obsidian-style-settings/releases/tag/1.0.9) | `obsidian-style-settings` | 1.0.9 | 主题样式设置 |
| [Homepage](https://github.com/mirnovov/obsidian-homepage/releases/tag/4.5.0) | `homepage` | 4.5.0 | 启动主页 |
| [Linter](https://github.com/platers/obsidian-linter/releases/tag/1.32.0) | `obsidian-linter` | 1.32.0 | 格式和属性整理 |
| [Advanced Tables](https://github.com/tgrosinger/advanced-tables-obsidian/releases/tag/0.23.2) | `table-editor-obsidian` | 0.23.2 | 表格编辑 |
| [Calendar](https://github.com/liamcain/obsidian-calendar-plugin/releases/tag/1.5.10) | `calendar` | 1.5.10 | 日历导航 |
| [Advanced URI](https://github.com/vinzent03/obsidian-advanced-uri/releases/tag/2.0.0) | `obsidian-advanced-uri` | 2.0.0 | 通过链接调用命令 |
| [Commander](https://github.com/jsmorabito/obsidian-commander/releases/tag/0.5.12) | `cmdr` | 0.5.12 | 自定义工具栏 |
| [Periodic Notes](https://github.com/liamcain/obsidian-periodic-notes/releases/tag/0.0.17) | `periodic-notes` | 0.0.17 | 周期笔记 |
| [Tag Wrangler](https://github.com/pjeby/tag-wrangler/releases/tag/0.6.5) | `tag-wrangler` | 0.6.5 | 批量整理标签 |
| [Minimal Theme Settings](https://github.com/kepano/obsidian-minimal-settings/releases/tag/9.0.0) | `obsidian-minimal-settings` | 9.0.0 | Minimal 主题设置 |
| [Editor Width Slider](https://github.com/mugishomp/obsidian-editor-width-slider/releases/tag/1.0.5) | `editor-width-slider` | 1.0.5 | 调整编辑区宽度 |
| [Components](https://github.com/obsidian-components/obsidian-components-release/releases/tag/3.1.0) | `components` | 3.1.0 | 可复用组件 |
| [File Tree Alternative](https://github.com/ozntel/file-tree-alternative/releases/tag/2.6.0) | `file-tree-alternative` | 2.6.0 | 替代文件树 |
| [Pandoc Plugin](https://github.com/oliverbalfour/obsidian-pandoc/releases/tag/0.4.1) | `obsidian-pandoc` | 0.4.1 | 文档导出 |

## 外观与隐私

默认跟随系统明暗模式，字号 17，强调色为 `#2484eb`。
字体取决于系统安装情况。库内没有字体文件。
主题为 [Composer 0.5.0](https://github.com/vran-dev/obsidian-composer/tree/0.5.0)，附 MIT 许可。
多栏样式来自 [MCL](https://github.com/efemkay/obsidian-modular-css-layout/tree/59e4b0f90e107f2db670abeb6dfc45e246ca305c)，附 GPL-3.0 许可。
标题字号由 font-size.css 控制。

在自己的副本中写作。普通 Markdown 会进入 Git 的候选文件。
提交前检查 `git diff --cached`。已有配置的后续修改仍可被 Git 跟踪。
仓库跟踪初始配置。提交前检查 `data.json`，避免公开密钥、路径和个人记录。
工作区、最近文件记录和本机索引默认忽略。首次下载模型需要联网。

## 许可

本项目原创文档、模板、配置和脚本采用 [MIT License](LICENSE)。
[Composer](.obsidian/themes/Composer/LICENSE) 和 [MCL](.obsidian/snippets/MCL-LICENSE) 保留各自许可。
社区插件由各自的发布者授权，仓库不分发插件程序。
