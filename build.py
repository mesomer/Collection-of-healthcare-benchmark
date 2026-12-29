"""Regenerate CATALOG.md from the UTF-8 registry using Python 3.9+."""
import csv
from datetime import date
from pathlib import Path

root = Path(__file__).resolve().parent
groups = {}
seen = set()
with (root / "benchmarks.csv").open(encoding="utf-8", newline="") as f:
    for row in csv.DictReader(f):
        category, name = row["类别"], row["名称"]
        if not name or name in seen or None in row or any(
            v is None or "|" in v or "\n" in v for v in row.values()
        ):
            raise ValueError(f"检查名称和字段格式 {name}")
        seen.add(name)
        date.fromisoformat(row["核对日期"])
        for key in ("论文", "资源", "引用记录"):
            if (key == "论文" or row[key]) and not row[key].startswith("https://"):
                raise ValueError(f"{name} {key}")
        if bool(row["引用记录"]) != bool(row["引用数"]):
            raise ValueError(f"引用记录不完整 {name}")
        paper = f'[{row["来源"]}]({row["论文"]})'
        if row["引用数"]:
            paper += f' · [引 {int(row["引用数"])}]({row["引用记录"]})'
        access = row["资源类型"]
        if row["资源"]:
            access = f'[{access}]({row["资源"]})'
        groups.setdefault(category, []).append(
            f'| **{name}** · {row["协议"]} | {row["评测内容"]} | '
            f'{row["建议报告"]} | {paper} | {access} |'
        )

out = [
    "# 医学大模型评测目录",
    "",
    "[选型指南](README.md) · [筛选用 CSV](benchmarks.csv) · [检索与纳入依据](METHODS.md)",
    "",
    "按主要用途归类，每个版本只列一次。规模按论文口径，可能与当前下载版本不同。"
    "“建议报告”包含编者建议，原始评分协议以论文为准。引文为部分代表作的快照，空白不代表零引用。",
    "",
    "资源列标示入口类型。仓库可能只提供代码，数据页可能需要申请。受限提示并不穷尽，使用前请核对许可与数据协议。待核表示尚未确认独立资源。",
    "",
]
for i, (title, items) in enumerate(groups.items(), 1):
    out.append(f"- [{title}](#g{i})（{len(items)}）")
for i, (title, items) in enumerate(groups.items(), 1):
    out.extend([
        "", f'<a id="g{i}"></a>', "", f"## {title}", "",
        "| 名称 · 协议 | 评测内容 | 建议报告 | 论文与引用 | 资源 |",
        "| --- | --- | --- | --- | --- |", *items,
    ])
(root / "CATALOG.md").write_text("\n".join(out) + "\n", encoding="utf-8")
