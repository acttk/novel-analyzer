# novel-analyzer

网文拆解工具，系统化拆解网络小说，生成完整的仿写工具包。适配 ChatGPT、Claude、Gemini、Cursor、Claude Code 等任何AI平台。

## 核心思路

> **拆解 = 提取可复用的写作技巧**

专业作者的方法论：

1. **扫榜**：分析热门榜单，洞察题材、人设、切入点
2. **拆文**：拆解大纲节奏与剧情素材，建立个人模块库
3. **仿写**：学习并运用钩子、爽感、期待感等核心技巧

## 流程总览

```mermaid
flowchart LR
    classDef entry fill:#f0f0f0,color:#333,stroke:#999,stroke-width:1px
    classDef phase fill:#e8f4fd,color:#1a1a2e,stroke:#4a9be8,stroke-width:1px
    classDef final fill:#fce4ec,color:#333,stroke:#e57373,stroke-width:1px

    entry{{"用户提供小说"}}:::entry

    subgraph S1 [" 解析阶段"]
        parse["章节拆分"]:::phase
        estimate["资源预估"]:::phase
    end

    subgraph S2 [" 分析阶段"]
        analyze["逐章分析"]:::phase
        summary["运行时笔记"]:::phase
    end

    subgraph S3 [" 生成阶段"]
        overview["全书总结"]:::final
        recipe["仿写配方"]:::final
    end

    entry --> parse
    parse --> estimate
    estimate -->|用户确认| analyze
    analyze --> summary
    summary --> overview
    overview --> recipe
```

## 安装

**方式一** 直接告诉 AI：

```
安装这个 skill https://github.com/acttk/novel-analyzer
```

**方式二** 命令行：

```bash
git clone https://github.com/acttk/novel-analyzer.git
```

## 使用方式

### 在 Cursor 中使用

1. 克隆仓库到你的项目目录
2. 在 Cursor 中打开项目，AI 会自动读取 `SKILL.md` 作为上下文
3. 直接告诉 AI：`帮我分析这本小说：/path/to/novel.txt`

### 在 Claude Projects 中使用

1. 创建一个新的 Project
2. 上传 `SKILL.md` 和 `references/` 目录下的文件作为 Project Knowledge
3. 直接告诉 Claude 你想分析的小说

### 在 ChatGPT 中使用

1. 创建一个 Custom GPT
2. 在 Instructions 中粘贴 `SKILL.md` 的内容
3. 上传 `references/` 目录下的文件作为 Knowledge
4. 直接告诉 GPT 你想分析的小说

### 通过 API 使用

将 `SKILL.md` 的内容作为 `system_prompt` 传入：

```python
import openai

with open("SKILL.md", "r") as f:
    system_prompt = f.read()

response = openai.chat.completions.create(
    model="gpt-4",
    messages=[
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": "帮我分析这本小说：/path/to/novel.txt"}
    ]
)
```

### 手动使用脚本

```bash
# 解析小说
python scripts/parse_novel.py /path/to/novel.txt -o chapters.json

# 生成模板
python scripts/generate_templates.py "小说名" --output-dir ./output
```

## 产出物

| 产物 | 说明 |
|:-----|:-----|
| **章节分析文件** | 每章的情节、技巧、情绪、仿写要点 |
| **运行时笔记** | 人物档案、情节时间线、情绪曲线等 15 个文件 |
| **全书总结** | 整本小说的核心卖点、故事结构、技巧总结 |
| **仿写配方** | 直接可用的仿写框架、模板、检查清单 |

### 产出物结构

```
<小说名>/
├── chapters/                    # 章节分析文件
│   ├── 0001-第一章-标题-分析.md
│   ├── 0002-第二章-标题-分析.md
│   └── ...
├── running-summary/             # 运行时笔记（15 个文件）
│   ├── 00-genre-positioning.md  # 题材定位
│   ├── 05-characters.md         # 人物档案
│   ├── 09-emotional-curve.md    # 情绪曲线
│   └── ...
├── story-overview.md            # 全书总结
└── imitation-recipe.md          # 仿写配方（核心产物）
```

### running-summary 详情

| 文件 | 内容 |
|:-----|:-----|
| `00-genre-positioning.md` | 题材定位与核心卖点 |
| `01-golden-opening.md` | 黄金开头分析 |
| `02-golden-finger.md` | 金手指分析 |
| `03-plot-timeline.md` | 情节时间线 |
| `04-conflict-engine.md` | 冲突引擎 |
| `05-characters.md` | 人物档案 |
| `06-relationships.md` | 人物关系 |
| `07-world-building.md` | 世界观设定 |
| `08-expectation-management.md` | 期待感管理 |
| `09-emotional-curve.md` | 情绪曲线 |
| `10-foreshadowing.md` | 伏笔与回收 |
| `11-style-notes.md` | 文笔风格 |
| `12-pacing-notes.md` | 节奏笔记 |
| `13-structural-template.md` | 结构模板 |
| `14-commercial-positioning.md` | 商业定位 |

## 知识体系

各参考文档位于 `references/` 目录：

| 文件 | 内容 |
|:-----|:-----|
| `analysis_dimensions.md` | 分析维度参考，包含潜台词、情绪效果、技巧分析等 |
| `chapter-analysis-template.md` | 章节分析模板 |
| `imitation-recipe-template.md` | 仿写配方模板 |
| `output-structure.md` | 产物结构说明 |

## 高级功能

### 断点续传

如果分析中断，可以从上次中断的地方继续，不重复分析已完成的章节。

### 并行度控制

| 并行度 | 章节/批 | 适用场景 |
|:-------|:--------|:---------|
| 低 | 5 章 | 网络不稳定 |
| 中 | 10 章 | 默认，平衡速度和稳定性 |
| 高 | 20 章 | 网络稳定，追求速度 |

### 进度显示

```
## 分析进度

- **已完成**：100/680 章（14.7%）
- **当前批次**：第 11 批（101-110 章）
- **预计剩余时间**：约 2.5 小时
- **预计完成时间**：2026-06-28 23:00
```

## 速度

| 小说规模 | 预计时间 |
|:---------|:---------|
| 100 章 | 30-60 分钟 |
| 300 章 | 1-2 小时 |
| 680 章 | 3-4 小时 |

## 目录结构

```
novel-analyzer/
├── README.md                         # 本文件
├── SKILL.md                          # 主文件（任何 AI 都能用）
├── scripts/
│   ├── parse_novel.py                # 章节解析脚本
│   └── generate_templates.py         # 模板生成脚本
└── references/
    ├── analysis_dimensions.md        # 分析维度参考
    ├── chapter-analysis-template.md  # 章节分析模板
    ├── imitation-recipe-template.md  # 仿写配方模板
    └── output-structure.md           # 产物结构说明
```

## 适用平台

**AI 平台** ChatGPT · Claude · Gemini · Cursor · Claude Code · 文心一言 · 通义千问

**小说平台** 起点中文网 · 番茄小说 · 晋江文学城 · 知乎盐言故事

## 常见问题

**Q：分析质量怎么样？**
A：基于 672 章小说的实战验证，分析质量稳定。每个章节都用原文引用支撑，关注"为什么这么写"和"怎么借鉴"。

**Q：能分析什么类型的小说？**
A：主要针对网络小说（都市、玄幻、言情、系统流等），也支持其他类型。

**Q：分析文件能直接用吗？**
A：可以。仿写配方包括模板、检查清单、示例，可以直接用于写作。

## 贡献

欢迎贡献新功能、补充知识库、更新分析模板。

## 许可证

MIT License
