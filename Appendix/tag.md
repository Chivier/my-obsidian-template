# 标签规则

目录表示归属，标签帮助跨目录查找。状态写在 status 属性里。

| 类别 | 示例 | 使用时机 |
| --- | --- | --- |
| 类型 | `t/note`、`t/paper`、`t/clipping` | 区分笔记、论文、剪藏 |
| 输出类型 | `t/blog`、`t/techblog`、`t/develop`、`t/writings`、`t/slides` | 按成果形式选择 |
| 项目 | `p/catalog` | 需要跨目录查找项目资料时 |
| 主题 | `ai/rag`、`systems`、`tools`、`history/china` | 用最具体的已有主题 |
| 来源 | `from/web` | 需要按渠道筛选时 |

使用小写。英文多词名用短横线连接。最多两级。
通常选一到三个。按类型、项目、主题、来源排序。
已有 `ai/rag` 就移除 `ai`。先查现有写法，再新增标签。

```yaml
---
created: 2026-01-01
updated: 2026-01-03
tags:
  - t/develop
  - p/catalog
  - tools
---
```

五个编号目录下的 Markdown 都要有这三项。
日期使用实际日期。标签用列表，不加井号。
可在标签面板检查重复项。批量改名前先核对引用和查询。
