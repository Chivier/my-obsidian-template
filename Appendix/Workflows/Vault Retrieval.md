# 本地检索

已知标题时先搜文件名。精确词和反向链接直接搜正文。
Zvec-Grep 提供语义搜索，也能给全文匹配排序。
在仓库根目录使用 Bash、Node.js 22 以上版本、npm 和 ripgrep。

```bash
rg --files -g '*.md' | rg -i 'catalog'
rg -n -F -g '*.md' '[[Catalog]]'
search=.agents/skills/zvec/scripts/search.sh
bash "$search" setup
bash "$search" index
bash "$search" status --check-ready
bash "$search" query '如何查找图书馆藏书' --limit 5 --preview short
bash "$search" query --fts '馆藏' -g '3-Projects/**' --limit 5
bash "$search" query --hybrid '图书检索' --fts '馆藏' --fuse --limit 5
```

setup 按锁文件安装 Zvec-Grep 0.2.1。首次建库会下载模型。
模型为 local/potion-multilingual-128m，使用本机 CPU。
direct 模式按需运行，无后台监听。查询默认读取已有索引。
批量改动后运行一次 index。需要最新结果可加 `--refresh wait`。

覆盖五个编号目录、Appendix、Templates、Day Planners 和 Homepage。
只收录不超过 8 MiB 的 Markdown。排除系统备份和复核目录。
索引位于 .zvec-grep。每台设备各自重建，禁止同步。
依赖和模型分别放在 XDG 数据和缓存目录下的 obsidian-template-search。

结果条数按片段计算。多条结果可能指向同一页。
检查失败、截断或过期提示。没有命中时改查文件名和原文。
