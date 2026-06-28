# 产物结构说明

本文件定义 `novel-analyzer` Skill 拆书过程中的标准产物目录和每个文件的用途。

所有产物都放在工作区下的：

```
<workspace>/novel-analysis/<novel-name>/
```

## 目录结构

```
<novel-name>/
├── chapters/                           # 每章独立分析
│   ├── 0001-第一章-标题.md
│   ├── 0002-第二章-标题.md
│   └── ...
├── running-summary/                    # 持续更新的全局总结
│   ├── 00-genre-positioning.md         # 题材定位与核心卖点
│   ├── 01-golden-opening.md            # 开局与黄金三章
│   ├── 02-golden-finger.md             # 金手指/外挂系统
│   ├── 03-plot-timeline.md             # 情节时间线
│   ├── 04-conflict-engine.md         # 冲突与压力设计
│   ├── 05-characters.md                # 人物档案
│   ├── 06-relationships.md             # 人物关系网
│   ├── 07-world-building.md            # 世界观与设定
│   ├── 08-expectation-management.md    # 期待感、悬念、钩子
│   ├── 09-emotional-curve.md           # 情绪/爽点曲线
│   ├── 10-foreshadowing.md             # 伏笔与回收
│   ├── 11-style-notes.md               # 文笔风格观察
│   ├── 12-pacing-notes.md              # 节奏与更新感
│   ├── 13-structural-template.md       # 可迁移结构模板
│   └── 14-commercial-positioning.md  # 商业与市场定位
├── story-overview.md                   # 小说故事总览
└── imitation-recipe.md                 # 仿写创作配方（核心产物）
```

## 文件用途与更新规则

### chapters/NNNN-第N章-标题.md

**用途**：记录单章的详细分析。

**更新规则**：

- 每读完一章新建一个文件。
- 按 `references/chapter-analysis-template.md` 格式填写。
- 本章新增的人物、设定、伏笔、关系变化必须在此标注。

### running-summary/ 文件

**用途**：把分散在各章的信息聚合成可查阅的笔记。

**更新规则**：

- 每读完一章后，用本章分析去更新相关文件。
- 新增内容追加到末尾或相应章节。
- 发现 earlier 结论错误时直接修订，并注明修订原因。
- 保持简洁，避免把 chapter 文件里的完整段落复制进来。

各文件重点：

| 文件 | 记录内容 |
|---|---|
| `00-genre-positioning.md` | 题材、子类型、卖点、目标读者 |
| `01-golden-opening.md` | 前三章结构、开局钩子、信息密度 |
| `02-golden-finger.md` | 金手指类型、规则、限制、爽点节奏 |
| `03-plot-timeline.md` | 按时间/章节顺序排列的关键事件 |
| `04-conflict-engine.md` | 冲突类型、反派、压力升级曲线 |
| `05-characters.md` | 人物卡：目标、动机、标签、口头禅、弧光 |
| `06-relationships.md` | 人物关系图及变化节点 |
| `07-world-building.md` | 设定条目、势力、地图、规则 |
| `08-expectation-management.md` | 悬念表、钩子类型、伏笔回收计划 |
| `09-emotional-curve.md` | 情绪高低点、爽点分布、评论点设计 |
| `10-foreshadowing.md` | 伏笔内容、首次章节、回收章节、效果 |
| `11-style-notes.md` | 风格关键词、句式模板、标志性表达 |
| `12-pacing-notes.md` | 每章推进量、节奏标签、更新感设计 |
| `13-structural-template.md` | 可复用的叙事骨架、阶段比例 |
| `14-commercial-positioning.md` | 书名/简介风格、平台适配、更新策略 |

### story-overview.md

**用途**：读完全书后，对原小说的完整总结。

**生成时机**：最后一章分析完成后。

**内容**：

- 小说整体梗概（500–2000 字）
- 主要人物命运
- 世界观总结
- 主线与结局
- 作者的核心表达或主题

### imitation-recipe.md

**用途**：核心产物。把原小说的成功经验提炼成可执行的仿写指南。

**生成时机**：`story-overview.md` 完成后。

**内容**：

- 仿写目标概述
- 可直接套用的结构模板
- 人物设计公式
- 金手指/世界观设计建议
- 节奏与爽点安排
- 风格模仿要点
- 开局仿写示例
- 推荐章节功能分配表

详见 `references/imitation-recipe-template.md`。

## 命名规范

- 章节文件：`0001-第一章-标题.md`（数字补零 4 位，保留原标题）
-  running-summary 文件：`NN-简短英文名.md`
- 全部使用 Markdown，UTF-8 编码
