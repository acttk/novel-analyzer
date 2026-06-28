#!/usr/bin/env python3
"""
Parse a novel file (TXT / Markdown / DOCX) into chapters.

Usage:
    python parse_novel.py <path-to-novel> [--output chapters.json]

Output JSON schema:
    {
        "metadata": {
            "source_path": "...",
            "format": "txt|md|docx",
            "total_chapters": 120,
            "total_word_count": 350000
        },
        "chapters": [
            {"index": 1, "title": "第一章 风起", "content": "...", "word_count": 2100},
            ...
        ]
    }
"""

import argparse
import json
import re
import sys
from pathlib import Path


def detect_encoding(file_path: Path) -> str:
    """Try common encodings in order."""
    for encoding in ["utf-8", "utf-8-sig", "gbk", "gb2312", "gb18030", "big5"]:
        try:
            file_path.read_text(encoding=encoding)
            return encoding
        except UnicodeDecodeError:
            continue
    raise ValueError(f"Could not detect encoding for {file_path}")


def read_text_file(file_path: Path) -> str:
    encoding = detect_encoding(file_path)
    return file_path.read_text(encoding=encoding)


def read_docx_file(file_path: Path) -> str:
    try:
        import docx
    except ImportError:
        raise RuntimeError(
            "python-docx is required for DOCX support. "
            "Install it with: pip install python-docx"
        )
    doc = docx.Document(str(file_path))
    paragraphs = [p.text.strip() for p in doc.paragraphs if p.text.strip()]
    return "\n\n".join(paragraphs)


def infer_format(file_path: Path) -> str:
    suffix = file_path.suffix.lower()
    if suffix == ".txt":
        return "txt"
    if suffix in (".md", ".markdown"):
        return "md"
    if suffix == ".docx":
        return "docx"
    raise ValueError(f"Unsupported file format: {suffix}")


CHAPTER_PATTERNS = [
    re.compile(r"^(\s*第\s*[一二三四五六七八九十百千万零\d]+\s*[章回卷节]\s*[:：\s]*.*)$", re.MULTILINE),
    re.compile(r"^(\s*Chapter\s+\d+\s*[:：\s]*.*)$", re.MULTILINE | re.IGNORECASE),
    re.compile(r"^(\s*#{1,2}\s+.*)$", re.MULTILINE),
]


def split_chapters(text: str, fmt: str) -> list[dict]:
    """Split novel text into chapters based on common heading patterns."""
    # Normalize line endings
    text = text.replace("\r\n", "\n").replace("\r", "\n")

    # Pick the pattern that produces the most reasonable splits.
    # Each split is a tuple: (start, end, is_heading).
    best_splits = None
    best_count = 0

    for pattern in CHAPTER_PATTERNS:
        splits = []
        last_end = 0
        heading_count = 0
        for match in pattern.finditer(text):
            start = match.start()
            if start > last_end:
                splits.append((last_end, start, False))
            splits.append((start, match.end(), True))
            heading_count += 1
            last_end = match.end()
        if last_end < len(text):
            splits.append((last_end, len(text), False))

        if heading_count > best_count:
            best_count = heading_count
            best_splits = splits

    if best_splits is None or best_count < 2:
        # Fallback: treat the whole text as one chapter
        return [
            {
                "index": 1,
                "title": "全文",
                "content": text.strip(),
                "word_count": len(text.strip()),
            }
        ]

    chapters = []
    chapter_idx = 0
    current_title = None

    for start, end, is_heading in best_splits:
        segment = text[start:end].strip()
        if not segment:
            continue

        if is_heading:
            current_title = segment
            continue

        chapter_idx += 1
        title = current_title or f"第{chapter_idx}章"
        chapters.append(
            {
                "index": chapter_idx,
                "title": title,
                "content": segment,
                "word_count": len(segment),
            }
        )
        current_title = None

    return chapters


def parse_novel(file_path: Path) -> dict:
    fmt = infer_format(file_path)
    if fmt == "docx":
        text = read_docx_file(file_path)
    else:
        text = read_text_file(file_path)

    chapters = split_chapters(text, fmt)
    total_word_count = sum(c["word_count"] for c in chapters)

    return {
        "metadata": {
            "source_path": str(file_path.resolve()),
            "format": fmt,
            "total_chapters": len(chapters),
            "total_word_count": total_word_count,
        },
        "chapters": chapters,
    }


def main():
    parser = argparse.ArgumentParser(description="Parse a novel into chapters.")
    parser.add_argument("novel_path", help="Path to the novel file")
    parser.add_argument("--output", "-o", help="Path to write JSON output")
    args = parser.parse_args()

    file_path = Path(args.novel_path)
    if not file_path.exists():
        print(f"Error: File not found: {file_path}", file=sys.stderr)
        sys.exit(1)

    result = parse_novel(file_path)

    output_json = json.dumps(result, ensure_ascii=False, indent=2)
    if args.output:
        out_path = Path(args.output)
        out_path.write_text(output_json, encoding="utf-8")
        print(f"Wrote {out_path}")
    else:
        print(output_json)


if __name__ == "__main__":
    main()
