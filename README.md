## 文档说明

| 字段 | 内容 |
| --- | --- |
| 文档名称 | calculus-playbook 项目入口 |
| 创建者 | Codex（根据用户需求创建） |
| 创建日期 | 2026-08-22 |
| 创建日志 | 建立微积分学习、记录、程序实践和知识输出仓库。 |
| 更新者 | Codex |
| 更新日期 | 2026-08-22 |
| 更新日志 | 根据封面确认教材，并补充专属章节路线入口；按中国工作日和法定节假日重排学习周。 |
| 输入文档 | 用户请求；用户提供的《普林斯顿微积分读本（修订版）》封面图片；出版社书目页；2026 年国务院节假日安排；用户补充的 2027 年春节假期 |
| 范围 | 学习计划、过程记录、程序实验、Notion/Obsidian 友好输出；不包含具体教材版权内容。 |

# calculus-playbook

一个把“读完普林斯顿微积分”变成可执行学习项目的仓库：读书、做题、写程序、复盘和沉淀都留在同一处。

## 从这里开始

1. 先阅读 [教材档案](docs/00-book-profile.md)，再阅读 [学习计划](docs/01-study-plan.md)。
2. 每周复制 [周计划模板](docs/templates/weekly-plan.md)，每次学习填写 [学习记录模板](docs/templates/session-log.md)。
3. 按 [程序项目路线](docs/03-programming-track.md) 给每个数学模块交付一个小程序或可视化。
4. 用 [知识输出规范](docs/04-knowledge-export.md) 把成熟笔记同步到 Notion 或 Obsidian。
5. 每周结束更新 [进度看板](docs/progress.md) 和 `logs/` 下的周复盘。

## 目录

```text
calculus-playbook/
├─ docs/
│  ├─ 00-book-profile.md           # 《普林斯顿微积分读本（修订版）》档案和章节表
│  ├─ 01-study-plan.md             # 24 个有效学习周的专属计划和验收门槛
│  ├─ 02-learning-system.md        # 每周节奏、做题和复盘规则
│  ├─ 03-programming-track.md      # 数学模块对应的程序项目
│  ├─ 04-knowledge-export.md       # Notion / Obsidian 输出约定
│  ├─ progress.md                  # 当前进度和下一步
│  └─ templates/                   # 学习记录、概念卡、题集、项目模板
├─ notes/                          # 已整理的概念笔记（按主题而非日期组织）
├─ logs/                           # 原始学习日志和周复盘
├─ projects/                       # 较完整的可视化、建模和应用项目
├─ programs/                       # 可直接运行的小程序
└─ exports/                        # 导出前的整理稿；不提交外部平台凭据
```

## 当前假设

当前教材已确认：Adrian Banner 的《普林斯顿微积分读本（修订版）》（英文原书 The Calculus Lifesaver）。计划按该书 30 章、两个附录和约 754 页的结构编排；中文译本的版次页码如有差异，以你手头书的目录为准。学习周只计算周一至周五，周末、中国法定节假日和调休上班日都不排学习。

## 快速运行

需要 Python 3.11+。第一批程序只使用标准库：

```powershell
python programs/01_newton_method.py
python programs/02_riemann_sum.py
```

交互实验可直接用浏览器打开 `programs/derivative_explorer.html`，拖动滑块观察函数值、切线斜率和局部线性近似的变化。

## 完成标准

完成不是“翻过最后一页”，而是每个模块都留下四类证据：能用自己的话解释核心概念；完成一组有错题记录的题目；交付一个程序或实验；写下一个可迁移到真实问题的应用说明。
