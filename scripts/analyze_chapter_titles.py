#!/usr/bin/env python3
import argparse
import json
import re
import statistics
import sys
from collections import Counter, defaultdict
from pathlib import Path


SKIP_TITLES = {
    "版权信息", "编委会", "前言", "序言", "目录", "后记",
    "内容简介", "作者简介", "出版信息", "扉页", "引言", "序",
}
KEYWORDS = [
    "青春", "时光", "少年", "少女", "女孩", "男孩", "夏天", "冬日",
    "春天", "秋天", "妈妈", "爸爸", "老师", "同桌", "毕业", "高考",
    "喜欢", "暗恋", "友情", "梦想", "成长", "校园", "教室", "操场",
    "放学", "晚自习", "纸条", "校服", "考试", "成绩", "未来", "远方",
    "回忆", "旧", "信", "书", "海", "风", "雨", "雪", "花", "树",
    "星", "月", "光", "梦", "我们", "你们", "他们", "你", "我", "爱",
    "再见", "告别", "孤独", "温柔", "勇敢", "秘密", "遇见", "等待",
    "回家", "学校", "高三", "初二", "十七岁", "十八岁", "二十岁",
]


def analyze(path: Path) -> str:
    data = json.loads(path.read_text(encoding="utf-8"))
    season_words = defaultdict(list)
    season_titles = defaultdict(list)
    season_keywords = defaultdict(Counter)
    all_titles = []

    for book in data.values():
        season = book.get("season", "未标")
        for chapter in book.get("chapters", []):
            title = (chapter.get("title") or "").strip()
            words = chapter.get("words") or 0
            if not title or title in SKIP_TITLES:
                continue
            if re.fullmatch(r"[\d\s第章节部分卷]+", title):
                continue
            if words and words < 200:
                continue
            season_titles[season].append(title)
            season_words[season].append(words)
            all_titles.append(title)
            for keyword in KEYWORDS:
                if keyword in title:
                    season_keywords[season][keyword] += 1

    lines = [
        "# 章节标题信号分析（自动生成）",
        "",
        f"- 书籍：{len(data)} 册",
        f"- 有效章节标题：{len(all_titles)} 个",
        "",
        "## 四季统计",
        "",
        "| 季节 | 有效标题 | 章节字数中位数 | 平均标题长度 | 高频信号 |",
        "|---|---:|---:|---:|---|",
    ]
    for season in ["春", "夏", "秋", "冬"]:
        titles = season_titles[season]
        words = [value for value in season_words[season] if value]
        median = statistics.median(words) if words else 0
        avg_len = sum(map(len, titles)) / len(titles) if titles else 0
        top = "、".join(f"{word}({count})" for word, count in season_keywords[season].most_common(10))
        lines.append(f"| {season} | {len(titles)} | {median:g} | {avg_len:.2f} | {top} |")

    overall = Counter({keyword: sum(1 for title in all_titles if keyword in title) for keyword in KEYWORDS})
    lines.extend([
        "",
        "## 总体高频信号",
        "",
        "、".join(f"{word}({count})" for word, count in overall.most_common(20)),
        "",
        "## 标题形式",
        "",
        f"- 含逗号：{sum(1 for title in all_titles if '，' in title or ',' in title)}",
        f"- 含问号：{sum(1 for title in all_titles if '？' in title or '?' in title)}",
        f"- 含感叹号：{sum(1 for title in all_titles if '！' in title or '!' in title)}",
        "",
        "> 本结果只来自章节标题，不代表正文语言风格。",
    ])
    return "\n".join(lines) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(description="Analyze chapter-title signals from weread_toc.json")
    parser.add_argument("toc_json", type=Path, help="Path to weread_toc.json")
    parser.add_argument("--output", type=Path, help="Optional Markdown output path")
    args = parser.parse_args()

    if not args.toc_json.is_file():
        print(f"Error: file not found: {args.toc_json}", file=sys.stderr)
        sys.exit(1)

    result = analyze(args.toc_json)
    if args.output:
        args.output.write_text(result, encoding="utf-8")
        print(f"Wrote {args.output}")
    else:
        sys.stdout.reconfigure(encoding="utf-8")
        print(result, end="")


if __name__ == "__main__":
    main()
