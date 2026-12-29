"""Regenerate CATALOG.md and DATASETS.md from the UTF-8 registry using Python 3.9+."""
import csv
import re
from collections import defaultdict
from datetime import date
from pathlib import Path

root = Path(__file__).resolve().parent
datasets = defaultdict(list)
by_access = {key: [] for key in ("公开", "受限", "平台", "混合", "不公开", "待核")}
ids = set()
with (root / "datasets.csv").open(encoding="utf-8", newline="") as f:
    for row in csv.DictReader(f):
        key, status = row["编号"], row["获取方式"]
        if not re.fullmatch("[a-z0-9-]+", key) or key in ids:
            raise ValueError(f"检查数据集编号 {key}")
        ids.add(key)
        date.fromisoformat(row["核对日期"])
        if not row["数据或说明"].startswith("https://") or any(
            not v or "|" in v or "\n" in v for k, v in row.items() if k != "许可标注"
        ):
            raise ValueError(f"检查数据集字段 {key}")
        by_access[status].append(row)
        for position, name in enumerate(row["关联评测"].split(";")):
            if position == 0 and key.startswith("d") and key[1:].isdigit():
                datasets[name].insert(0, row)
            else:
                datasets[name].append(row)

groups = {}
anchors = {}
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
        if not datasets[name]:
            raise ValueError(f"未关联数据集 {name}")
        anchor = "b-" + datasets[name][0]["编号"]
        if anchor in anchors.values():
            raise ValueError(f"请为 {name} 单列主要数据来源")
        anchors[name] = anchor
        access = row["资源类型"]
        if row["资源"]:
            access = f'[{access}]({row["资源"]})'
        links = []
        for i, dataset in enumerate(datasets[name]):
            label = dataset["数据集"] if i else "数据·" + dataset["获取方式"]
            links.append(f'[{label}](DATASETS.md#{dataset["编号"]})')
        access += "<br>" + "<br>".join(links)
        groups.setdefault(category, []).append(
            f'| <a id="{anchor}"></a>**{name}** · {row["协议"]} | {row["评测内容"]} | '
            f'{row["建议报告"]} | {paper} | {access} |'
        )

if set(datasets) != seen:
    raise ValueError(f"数据集指向未知评测 {set(datasets) - seen}")

out = [
    "# 医学大模型评测目录",
    "",
    "[分类索引](README.md) · [数据集](DATASETS.md) · [CSV](benchmarks.csv) · [检索与纳入依据](METHODS.md)",
    "",
    "按主要用途归类，每个版本只列一次。规模按论文口径，可能与当前下载版本不同。"
    "“指标与比较方法”列出可供比较的指标，原论文未必全部采用。仅部分论文附有检索时的引用次数。",
    "",
    "资源栏链接至代码库、数据页或项目主页。部分数据须另行申请，使用前请核对许可。“待核”表示暂未确认资源地址。",
    "",
]
for i, (title, items) in enumerate(groups.items(), 1):
    out.append(f"- [{title}](#g{i})（{len(items)}）")
for i, (title, items) in enumerate(groups.items(), 1):
    out.extend([
        "", f'<a id="g{i}"></a>', "", f"## {title}", "",
        "| 名称 · 评测方式 | 评测内容 | 指标与比较方法 | 论文与引用 | 项目与数据 |",
        "| --- | --- | --- | --- | --- |", *items,
    ])
(root / "CATALOG.md").write_text("\n".join(out) + "\n", encoding="utf-8")

index = [
    "# 医学评测数据集及获取条件", "",
    "[返回目录](CATALOG.md) · [下载数据集索引](datasets.csv)", "",
    "查找某项研究的材料，可在评测目录中点击“数据”。下表按获取条件排列，"
    "点击数据集名称可查看下载页、申请办法或论文中的数据声明。"
    "同一原始数据库可对应多项评测，表中只列本次核实的关联。", "",
    "能否修改、再分发或商用，取决于具体许可。"
    "许可栏摘录数据卡或作者声明，空白表示未核实。代码许可不自动适用于配套数据。"
    "本次核对日期为 2026-12-29，未申请受限数据或逐一试下载。", "",
]
descriptions = {
    "公开": "作者提供公开下载地址或在仓库中附有数据。",
    "受限": "作者限制访问，部分需注册、接受条款或申请授权。",
    "平台": "研究者提交算法，原始数据留在评测平台。",
    "混合": "同一研究使用多份材料，各自的获取条件不同。",
    "不公开": "论文或项目明确说明不分发的部分。",
    "待核": "尚未核实完整数据的获取方式。",
}
for status, items in by_access.items():
    index.append(f"- [{status}](#{status})（{len(items)}）　{descriptions[status]}")
for status, items in by_access.items():
    index.extend(["", f"## {status}", "", "| 数据集或资料 | 许可 | 使用说明 | 评测 |",
                  "| --- | --- | --- | --- |"])
    for row in items:
        links = [f"[{name}](CATALOG.md#{anchors[name]})"
                 for name in row["关联评测"].split(";")]
        index.append(
            f'| <a id="{row["编号"]}"></a>[{row["数据集"]}]({row["数据或说明"]}) '
            f'| {row["许可标注"]} | {row["使用说明"]} | {"、".join(links)} |'
        )
(root / "DATASETS.md").write_text("\n".join(index) + "\n", encoding="utf-8")
