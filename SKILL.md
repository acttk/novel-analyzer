---
name: novel-analyzer
description: Incrementally deconstruct a web novel chapter-by-chapter to produce a complete set of imitation-ready reference files, including per-chapter analysis, running summaries, a story overview, and a final imitation recipe. Use when the user wants to analyze,拆解,拆书, or imitate a web novel provided as TXT/Markdown/DOCX, especially for the purpose of writing a风格相似 or精神内核一致 imitation work.
---

# Novel Analyzer

Systematically deconstruct a web novel by reading it chapter-by-chapter. The end goal is not just analysis—it is to produce a complete "imitation toolkit" that lets the user write a new novel with the same style, structure, and emotional engine.

## The Final Goal

Everything produced by this Skill feeds one objective: **enabling imitation writing**.

The deliverables are:

1. **Per-chapter analysis files** — what happens in each chapter and how it works.
2. **Running summary files** — continuously updated notes on plot, characters, world, style, pacing, etc.
3. **Story overview** — a full summary of the source novel after the last chapter.
4. **Imitation recipe** — the core deliverable: a structured guide for writing a new novel in the same mold.

See `references/output-structure.md` for the complete file layout.

## 核心原则：真正像网文作者那样思考

**不要用分析框架套内容，而是真正像一个网文作者那样思考。**

当你看到一段情节时，不要想："这是什么技巧？属于哪个分类？"

而是想：
- "这个打脸方式很巧妙，用专业眼光+医学知识，既强化人设又制造笑点"
- "我要是写类似场景，可以借鉴这个思路"
- "这段对话的笑点在于：女coser以为他终于'开窍'，结果他真的是在看脚"

### 分析要自然，不要模板化

**不要每个章节都列出所有技巧**，有些章节根本不适用。只分析真正值得分析的点。

**要用原文引用支撑分析**，比如：
> "王楚落摆摆手，解释道：你误会了，我刚刚认真观察了一下，你的左脚趾甲有病变的先兆..."
> → 这段对话的笑点在于：女coser以为他终于"开窍"，结果他真的是在看脚

**要关注"为什么这么写"和"怎么借鉴"**，而不是"这是什么技巧"。

## Workflow

### 1. Accept the source novel

Ask for the novel file path if not provided. Supported formats (in priority order):

1. `.txt`
2. `.md` / `.markdown`
3. `.docx` (requires `python-docx`)

### 2. Parse and split into chapters

Run `scripts/parse_novel.py` with the file path. The script returns:

- `metadata`: source path, format, total chapters, total word count
- `chapters`: list of `{index, title, content, word_count}`

If parsing fails, report the exact error and ask the user to confirm encoding or format.

**处理章节编号问题**：
- 如果原小说有重复章节编号（如两个"第十章"），需要创建文件名和章节编号的映射
- 如果有加料版本和正常版本混合，需要识别并标记

**分卷检测**：
- 尝试自动检测分卷标记（如"第一卷"、"卷一"、"篇一"等）
- 如果检测到，记录分卷信息
- 如果没有检测到，跳过分卷分析，按照章节来

### 3. 预估并确认（重要！）

**在开始分析之前，必须先向用户展示预估信息，等待用户确认后再开始。**

#### 3.1 分析小说基本信息

```markdown
## 小说基本信息

- **书名**：XXX
- **总章节数**：XXX章
- **总字数**：约XXX万字
- **分卷情况**：X卷（如果检测到）/ 未检测到分卷
```

#### 3.2 预估资源消耗

```python
# 预估公式
tokens_per_chapter = 4000  # 平均每章（读取+生成）
total_tokens = chapter_count * tokens_per_chapter
error_margin = 0.3  # 误差范围30%

# 时间预估（批量处理，每批10章）
minutes_per_batch = 5  # 每批5分钟
total_batches = chapter_count / 10
total_hours = (total_batches * minutes_per_batch) / 60
```

#### 3.3 展示预估信息

```markdown
## 预估资源消耗

| 项目 | 预估值 | 误差范围 |
|------|--------|----------|
| Token消耗 | 约XXX万tokens | ±30% |
| 预计时间 | 约X-X小时 | ±30% |
| 分析文件数 | XXX个 | - |
| 产物文件数 | XXX个 | - |

**说明**：
- Token消耗取决于章节字数和分析深度，实际可能有±30%误差
- 时间取决于系统负载和agent响应速度，实际可能有±30%误差
- 如果章节字数差异大，误差可能更大
```

#### 3.4 等待用户确认

```markdown
## 确认

以上是预估信息，实际消耗可能有±30%误差。

请确认是否开始分析？
- 回复"开始"或"确认"开始分析
- 回复"取消"取消操作
- 回复其他内容可以调整参数
```

**重要**：必须等待用户发出确定的回复（如"开始"、"确认"、"可以"等）后，才能进行下一步操作。

### 4. Initialize the analysis workspace

Create the output directory:

```
<workspace>/novel-analysis/<novel-name>/
├── chapters/                    # 章节分析文件
├── running-summary/             # 运行时笔记文件
├── story-overview.md            # 全书总结
├── imitation-recipe.md          # 仿写配方
└── temp/                        # 中间产物（batch prompt、json等）
```

**文件管理规范**：
- 分析文件命名：`{章节编号}-分析.md`
- 中间产物放在 `temp/` 目录
- 保持目录结构清晰

### 4. Read reference documents

Before analyzing, read:

- `references/analysis_dimensions.md` — **最重要：包含分析视角指导**，必须用网文作者/读者视角分析，不是文学分析视角。
- `references/output-structure.md` — what files to maintain and how to update them.
- `references/chapter-analysis-template.md` — format for each chapter file.
- `references/imitation-recipe-template.md` — format for the final imitation recipe.

### 5. Analyze chapter by chapter

**批量处理方案**（推荐）：

对于长篇小说（100+章），使用批量处理优化速度：

1. **每批处理10章**（可配置）：用agent并行处理，每个agent独立分析10章
2. **速度优化**：每章0.3-0.5分钟，总时间3-4小时（680章）
3. **上下文独立**：每个章节是独立的文本，不需要其他章节的上下文

**并行度控制**：

用户可以选择并行度（每批处理的章节数）：
- 低并行（5章/批）：更稳定，适合网络不稳定的情况
- 中并行（10章/批）：默认，平衡速度和稳定性
- 高并行（20章/批）：更快，适合网络稳定的情况

**批量处理流程**：
```
1. 读取章节列表
2. 检查断点续传状态（见下文）
3. 分批（每批N章，N为并行度）
4. 为每批生成prompt
5. 用agent并行处理
6. 检查结果
7. 更新进度显示
8. 重复直到完成
```

**断点续传**：

如果分析中断（网络问题、超时等），可以从上次中断的地方继续：

1. **记录进度**：在 `temp/progress.json` 中记录已分析的章节
2. **检查进度**：开始分析前检查是否有未完成的任务
3. **跳过已完成**：跳过已分析的章节，只处理未完成的
4. **继续分析**：从上次中断的地方继续

```json
// temp/progress.json 示例
{
  "novel_name": "小说名",
  "total_chapters": 680,
  "analyzed_chapters": [1, 2, 3, ..., 100],
  "last_analyzed": 100,
  "timestamp": "2026-06-28T20:30:00"
}
```

**进度显示**：

在分析过程中，显示进度信息：

```markdown
## 分析进度

- **已完成**：100/680章（14.7%）
- **当前批次**：第11批（101-110章）
- **预计剩余时间**：约2.5小时
- **预计完成时间**：2026-06-28 23:00
```

进度显示方式：
- 每完成一批，更新进度
- 显示已完成/总章节数
- 显示百分比
- 显示预计剩余时间

**单章分析流程**：

For every chapter, in order:

1. Read the chapter content.
2. **用网文作者的视角分析**：关注爽点、笑点、打脸、反差萌、暧昧、吃醋等情绪效果，分析"为什么这么写"和"怎么借鉴"。
3. Write `chapters/NNNN-第N章-标题.md` using the chapter analysis template.
4. **不要在每章分析后更新running-summary**，等所有章节分析完成后再统一更新。

**内容政策处理**：
- 如果章节含有色情/暴力等敏感内容，跳过并记录
- 记录跳过的章节，供用户参考

**错误处理**：
- 如果agent报错，自动重试（最多3次）
- 如果重试失败，记录错误并继续处理其他章节

### 6. Update running-summary

**在所有章节分析完成后**，基于全部分析文件更新running-summary：

1. **批量阅读分析文件**：分批读取所有分析文件（每批50章）
2. **提取关键信息**：从每个分析文件中提取情节、人物、技巧、情绪等信息
3. **更新running-summary**：基于汇总信息更新15个笔记文件

**更新方案**：
- 用agent并行更新（每个agent负责1-2个文件）
- 基于全部分析文件，而不是部分文件
- 保持信息完整性

### 7. Generate final deliverables

**在所有章节分析完成且running-summary更新后**，生成最终产物：

1. **读取所有分析文件**：分批读取所有分析文件，提取关键信息
2. **生成story-overview.md**：基于汇总信息生成全书总结
3. **生成imitation-recipe.md**：基于汇总信息生成仿写配方

**生成要求**：
- 基于全部分析文件，而不是部分文件
- 用原文引用支撑分析
- 提供具体的例子和借鉴点

### 8. Export as prompt（可选）

在生成最终产物后，可以导出为prompt格式，用于AI写作：

**导出内容**：
- `imitation-recipe.md` 的核心内容
- 关键技巧和模板
- 仿写检查清单

**导出格式**：
```markdown
# 仿写Prompt

## 基本信息
- 原著：《XXX》
- 类型：XXX
- 核心卖点：XXX

## 仿写框架
- 主角设定：XXX
- 女性角色：XXX
- 故事结构：XXX

## 核心技巧
1. XXX
2. XXX
3. XXX

## 检查清单
- [ ] XXX
- [ ] XXX
- [ ] XXX
```

**使用方式**：
- 将导出的prompt复制到AI写作工具
- 用于指导仿写创作
- 用于生成仿写大纲

### 9. Deliver to the user

Present the output directory path and briefly summarize what was produced. Offer next steps:

- Start planning the imitation novel using `imitation-recipe.md`.
- Export the recipe as a prompt for another AI or writing tool.
- Deep-dive into any specific dimension.

## Output Guidelines

- Write in Markdown.
- Use concrete observations, not vague impressions.
- Distinguish facts from interpretations.
- Optimize every file for reuse during imitation writing.
- **用原文引用支撑分析**，不要空谈。

## Error Handling

- If parsing fails, report the error and ask for clarification.
- If a chapter is unreadable, skip it and note the gap.
- If the user stops mid-analysis, save the current state and produce partial outputs.
- **如果agent报错，自动重试（最多3次）**。
- **如果重试失败，记录错误并继续处理其他章节**。

## 速度优化

### 批量处理方案

| 优化项 | 之前 | 之后 | 提升 |
|---|---|---|---|
| 每章处理方式 | 1个agent/章 | 1个agent/10章 | 10倍 |
| 每章耗时 | 1-2分钟 | 0.3-0.5分钟 | 3-4倍 |
| 总耗时（680章） | 约10-15小时 | 约3-4小时 | 3-4倍 |

### 优化建议

1. **批量处理**：每批10章，用agent并行处理
2. **延迟更新**：等所有章节分析完成后再更新running-summary
3. **分批阅读**：读取分析文件时，每批50章
4. **并行更新**：更新running-summary时，用agent并行更新
