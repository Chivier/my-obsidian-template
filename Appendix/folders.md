# 新笔记从哪里来，到哪里去

## 入口取决于创建方式

| 来源 | 首次落点 | 下一步 |
| --- | --- | --- |
| 普通新建或新建链接目标 | 默认跟随当前笔记目录 | 检查路径，必要时移动 |
| 在文件夹上点「新建笔记」 | 所选目录 | 已知归属时直接放好 |
| QuickAdd 的「收件箱」 | 0-Draft/ | 输入标题，再整理内容 |
| 未读链接、零散想法 | 手动存入 0-Draft/ | 补来源，决定是否长期保存 |
| 核心日记 | Day Planners/YYYY-MM-DD.md | 保留当天记录，提炼可复用内容 |
| 完整网页剪藏 | 指定 1-Knowledge/Clippings/ | 保留原文，另写主题页并互链 |
| 会议录音、原始转写 | Appendix/Meeting Transcripts/ | 纪要按决策范围归入项目或个人笔记 |
| 粘贴截图 | Appendix/Projects/figures/ | 在正文嵌入图片 |
| Zotero 论文 | 1-Knowledge/References/ | 按引用键命名，保留批注和手写区 |
| 论文或书籍 PDF | 手动放入 Appendix/books/ | 阅读笔记归入具体主题 |

「插入模板」只填内容。它不会替你移动文件。
核心模板用 Note、Clipping、Project。
论文由 Zotero Integration 调用 [[ZoteroTemplate]]。
日记自动调用 DailyTemplate。外部剪藏器要单独设保存目录。

## 整理时按顺序判断

1. 服务一个有明确完成条件的项目？
   放入 `3-Projects/项目名/`。技术记录和项目研究留在这里。
2. 解释学到的知识，或供日后查阅？
   放入 `1-Knowledge/主题/`。选择最具体的已有主题。
3. 表达自己的观点或作品？
   放入 `2-Notes/类型/`。技术文章用 TechBlog，随笔用 Writings。
4. 归属还不清楚？
   留在 `0-Draft/`。未完成的博客可用 Blog Draft。
5. 已停用但仍有价值？
   按原用途移入 `4-Archive/`。结项目录整体移到 Done。

## 同一件事可以留下几种笔记

日记里记下「读者搜不到旧书」。先查有没有相关项目。

- [[Catalog]] 记录搜索失败的复现步骤和修复条件。
- 关于检索原理的通用笔记放在 1-Knowledge/Systems。
- 自己写的改造复盘放在 2-Notes/TechBlog。
- 参考文章全文留在 Clippings。主题笔记链接回原文。

同一份原文只留一份。
有共同交付周期的一组素材可放在 Appendix/Projects/项目名。

## 从收件箱移出

先按标题、别名和来源查重。找到同一主题就合并到对应小节。
移动前检查反向链接和同名文件。移动后保留 created，更新 updated。
按 [[tag]] 清理标签，核对链接和附件。项目状态以 status 为准。
