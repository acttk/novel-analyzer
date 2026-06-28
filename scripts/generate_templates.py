#!/usr/bin/env python3
"""
Initialize the analysis workspace for a novel.

Usage:
    python generate_templates.py <novel-name> --output-dir <path>

Creates the directory structure and blank running-summary files
expected by the novel-analyzer workflow.
"""

import argparse
import sys
from pathlib import Path


RUNNING_SUMMARY_FILES = [
    ("00-genre-positioning.md", "# 题材定位与核心卖点\n\n（在拆章过程中持续更新）\n"),
    ("01-golden-opening.md", "# 开局与黄金三章\n\n（在拆章过程中持续更新）\n"),
    ("02-golden-finger.md", "# 金手指/外挂系统\n\n（在拆章过程中持续更新）\n"),
    ("03-plot-timeline.md", "# 情节时间线\n\n（在拆章过程中持续更新）\n"),
    ("04-conflict-engine.md", "# 冲突与压力设计\n\n（在拆章过程中持续更新）\n"),
    ("05-characters.md", "# 人物档案\n\n（在拆章过程中持续更新）\n"),
    ("06-relationships.md", "# 人物关系网\n\n（在拆章过程中持续更新）\n"),
    ("07-world-building.md", "# 世界观与设定\n\n（在拆章过程中持续更新）\n"),
    ("08-expectation-management.md", "# 期待感、悬念与钩子\n\n（在拆章过程中持续更新）\n"),
    ("09-emotional-curve.md", "# 情绪与爽点曲线\n\n（在拆章过程中持续更新）\n"),
    ("10-foreshadowing.md", "# 伏笔与回收\n\n（在拆章过程中持续更新）\n"),
    ("11-style-notes.md", "# 文笔风格观察\n\n（在拆章过程中持续更新）\n"),
    ("12-pacing-notes.md", "# 节奏与更新感\n\n（在拆章过程中持续更新）\n"),
    ("13-structural-template.md", "# 可迁移结构模板\n\n（在拆章过程中持续更新，读完后再汇总）\n"),
    ("14-commercial-positioning.md", "# 商业与市场定位\n\n（在拆章过程中持续更新）\n"),
]

STORY_OVERVIEW_TEMPLATE = """# 小说故事总览

> 读完所有章节后，在此生成对原小说的完整总览。

## 整体梗概

（500–2000 字）

## 主要人物命运

## 世界观总结

## 主题与核心表达

"""

IMITATION_RECIPE_TEMPLATE = """# 仿写创作配方

> 基于对原小说的完整拆解，提炼出的可执行仿写指南。
> 最终目标：用这套配方指导一部风格相似、精神内核一致的新网文创作。

## 一、仿写目标概述

## 二、可直接套用的结构模板

## 三、人物设计公式

## 四、金手指/世界观设计建议

## 五、节奏与爽点安排

## 六、风格模仿要点

## 七、开局仿写示例

## 八、推荐章节功能分配表

## 九、可借鉴的叙事技巧清单

## 十、平台与商业建议

"""


def create_workspace(novel_name: str, output_dir: Path) -> Path:
    base = output_dir / novel_name
    (base / "chapters").mkdir(parents=True, exist_ok=True)
    (base / "running-summary").mkdir(parents=True, exist_ok=True)

    for filename, content in RUNNING_SUMMARY_FILES:
        file_path = base / "running-summary" / filename
        file_path.write_text(content, encoding="utf-8")

    (base / "story-overview.md").write_text(STORY_OVERVIEW_TEMPLATE, encoding="utf-8")
    (base / "imitation-recipe.md").write_text(IMITATION_RECIPE_TEMPLATE, encoding="utf-8")

    return base


def main():
    parser = argparse.ArgumentParser(description="Initialize the novel analysis workspace.")
    parser.add_argument("novel_name", help="Name of the novel (used as directory name)")
    parser.add_argument("--output-dir", "-o", required=True, help="Parent directory for the analysis workspace")
    args = parser.parse_args()

    output_dir = Path(args.output_dir)
    base = create_workspace(args.novel_name, output_dir)
    print(f"Initialized analysis workspace: {base}")


if __name__ == "__main__":
    main()
