# Novel Analyzer

> 系统化拆解网络小说，生成完整的仿写工具包
>
> **任何AI模型都能使用** - ChatGPT、Claude、Gemini、文心一言、通义千问等

## 这是什么？

**Novel Analyzer** 是一个帮你"拆解"网络小说的工具。

想象一下：你看到一本很火的网文，想知道"它为什么这么火？""作者用了什么技巧？""我怎么写一本类似的？"

这个工具就是帮你做这件事的。

---

## 它能做什么？

### 输入

一本小说（TXT、Markdown、DOCX格式）

### 输出

一套完整的"仿写工具包"：

| 产物 | 说明 |
|------|------|
| **章节分析文件** | 每章的情节、技巧、情绪、仿写要点 |
| **运行时笔记** | 人物档案、情节时间线、情绪曲线等15个文件 |
| **全书总结** | 整本小说的核心卖点、故事结构、技巧总结 |
| **仿写配方** | 直接可用的仿写框架、模板、检查清单 |

---

## 使用方式

### 在 Cursor 中使用

1. 克隆仓库到你的项目目录：
```bash
git clone https://github.com/acttk/novel-analyzer.git
```

2. 在 Cursor 中打开项目，AI 会自动读取 `SKILL.md` 作为上下文

3. 直接告诉 AI：
```
帮我分析这本小说：/path/to/novel.txt
```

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
# 1. 克隆仓库
git clone https://github.com/acttk/novel-analyzer.git
cd novel-analyzer

# 2. 解析小说
python scripts/parse_novel.py /path/to/novel.txt -o chapters.json

# 3. 生成模板
python scripts/generate_templates.py "小说名" --output-dir ./output
```

---

## 产物结构

```
<小说名>/
├── chapters/                    # 章节分析文件
│   ├── 0001-第一章-标题.md
│   ├── 0002-第二章-标题.md
│   └── ...
├── running-summary/             # 运行时笔记（15个文件）
│   ├── 00-genre-positioning.md  # 题材定位
│   ├── 05-characters.md         # 人物档案
│   ├── 09-emotional-curve.md    # 情绪曲线
│   └── ...
├── story-overview.md            # 全书总结
├── imitation-recipe.md          # 仿写配方（核心产物）
└── temp/                        # 中间产物
```

### running-summary 详情

| 文件 | 内容 |
|------|------|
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

---

## 一个实际例子

假设你想分析一本都市重生小说：

### 输入
```
我想分析这本小说：/path/to/novel.txt
```

### 过程
1. 自动拆分章节（如680章）
2. 用并行agent分析（每批10章，约3-4小时）
3. 更新15个运行时笔记
4. 生成全书总结和仿写配方

### 输出
```
小说名-正式分析/
├── chapters/
│   ├── 0001-第一章-标题-分析.md
│   ├── 0002-第二章-标题-分析.md
│   ├── ...（共672个分析文件）
├── running-summary/
│   ├── 00-genre-positioning.md
│   ├── 05-characters.md
│   ├── 09-emotional-curve.md
│   ├── ...（共15个文件）
├── story-overview.md
└── imitation-recipe.md
```

---

## 速度

| 小说规模 | 预计时间 |
|----------|----------|
| 100章 | 30-60分钟 |
| 300章 | 1-2小时 |
| 680章 | 3-4小时 |

### 速度优化

| 优化项 | 之前 | 之后 | 提升 |
|--------|------|------|------|
| 每章处理方式 | 1个agent/章 | 1个agent/10章 | 10倍 |
| 每章耗时 | 1-2分钟 | 0.3-0.5分钟 | 3-4倍 |
| 总耗时（680章） | 约10-15小时 | 约3-4小时 | 3-4倍 |

---

## 高级功能

### 断点续传

如果分析中断（网络问题、超时等），可以从上次中断的地方继续，不重复分析已完成的章节。

### 并行度控制

用户可以选择并行度：
- 低并行（5章/批）：更稳定，适合网络不稳定的情况
- 中并行（10章/批）：默认，平衡速度和稳定性
- 高并行（20章/批）：更快，适合网络稳定的情况

### 进度显示

在分析过程中，显示进度信息：
```
## 分析进度

- **已完成**：100/680章（14.7%）
- **当前批次**：第11批（101-110章）
- **预计剩余时间**：约2.5小时
- **预计完成时间**：2026-06-28 23:00
```

### 导出为Prompt

可以将仿写配方导出为prompt格式，用于AI写作工具。

---

## 常见问题

**Q：分析质量怎么样？**
A：基于672章小说的实战验证，分析质量稳定。每个章节都用原文引用支撑，关注"为什么这么写"和"怎么借鉴"。

**Q：能分析什么类型的小说？**
A：主要针对网络小说（都市、玄幻、言情、系统流等），也支持其他类型。

**Q：分析文件能直接用吗？**
A：可以。仿写配方包括模板、检查清单、示例，可以直接用于写作。

**Q：需要我做什么？**
A：只需要提供小说文件路径，其他全自动。

**Q：支持什么格式？**
A：支持 TXT、Markdown、DOCX 格式。

---

## 目录结构

```
novel-analyzer/
├── README.md                         # 本文件
├── SKILL.md                          # 主文件（任何AI都能用）
├── scripts/
│   ├── parse_novel.py                # 章节解析脚本
│   └── generate_templates.py         # 模板生成脚本
└── references/
    ├── analysis_dimensions.md        # 分析维度参考
    ├── chapter-analysis-template.md  # 章节分析模板
    ├── imitation-recipe-template.md  # 仿写配方模板
    └── output-structure.md           # 产物结构说明
```

### 文件说明

| 文件 | 用途 | 适用对象 |
|------|------|----------|
| `SKILL.md` | 主文件，可直接复制到任何AI使用 | 所有用户 |
| `scripts/` | Python脚本，用于解析和模板生成 | 开发者 |
| `references/` | 参考文档，包含分析维度和模板 | 所有用户 |

---

## 许可证

MIT License

---

## 总结

**Novel Analyzer** = 把一本小说拆解成"仿写工具包"

- **输入**：一本小说
- **输出**：章节分析 + 运行笔记 + 全书总结 + 仿写配方
- **用途**：学习写作技巧、仿写创作、风格迁移

---

## 联系方式

- GitHub: https://github.com/acttk/novel-analyzer
- Issues: https://github.com/acttk/novel-analyzer/issues
