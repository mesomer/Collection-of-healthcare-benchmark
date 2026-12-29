"""Regenerate CATALOG.md, DATASETS.md and RELATED.md from the UTF-8 registry using Python 3.9+."""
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
    "[分类索引](README.md) · [广义医学评测](RELATED.md) · [数据集](DATASETS.md) · [CSV](benchmarks.csv) · [检索与纳入依据](METHODS.md)",
    "",
    "目录按主要用途归类，样本量取自论文或作者注明版本的评测集。"
    "“指标与比较方法”是编者的建议。部分论文附有检索时的引用次数。",
    "",
    "“项目与数据”栏提供项目链接和数据获取条件。“待核”表示资源地址或获取方式待确认。",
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
    "[返回目录](CATALOG.md) · [下载临床数据集索引](datasets.csv) · [广义医学评测与数据](RELATED.md)", "",
    "查找某项研究的材料，可在评测目录中点击“数据”。下表按获取条件排列，"
    "点击数据集名称可查看下载页、申请办法或论文中的数据声明。"
    "“评测”栏列出使用该数据集的相关研究。", "",
    "数据许可决定修改、再分发和商业使用的条件。"
    "许可栏摘录数据卡或作者声明，空白表示未核实。"
    "资料核对日期为 2026-12-29。", "",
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


# 保留已有分类的锚点，供首页和外部链接引用。
related_sections = {
    "genetics": ("人类遗传与疾病风险",
        "遗传变异检测有参考基因组可供逐位点核对。评估多基因风险评分时，还要看预测结果能否推广到不同人群。"),
    "single": ("单细胞与转录组数据分析",
        "整合来自不同实验室的数据时，既要消除批次差异，也要保留细胞类型之间的差异。"),
    "spatial": ("空间组学与组织成像",
        "同一组织可制成相邻切片，用于比较不同平台的检测结果。跨切片分析还涉及空间位置对齐与组织区域划分。"),
    "micro": ("显微图像与数字病理",
        "单个细胞的边界、病灶所在的图块和整张切片的诊断对应不同层级的标注。同一患者的图块应分在同一数据子集。"),
    "drug": ("分子性质与药物设计",
        "按分子骨架划分数据，可以减少结构相近的分子同时进入训练集和测试集的情况。生成任务还要考查候选分子的多样性与有效性。"),
    "causal": ("临床试验、疗效与药物安全",
        "真实患者只能观察到实际接受治疗后的结局。半模拟研究保留患者的协变量，另行生成已知治疗效应的结局，供估计结果核对。"),
    "imaging": ("影像重建与器官分割",
        "重建研究比较从原始采样信号恢复的图像与参考图像。分割研究比较解剖边界，通常同时报告重叠程度和表面距离。"),
    "radiology": ("放射诊断与乳腺筛查",
        "胸片上是否有异常、异常在何处、整次检查的诊断是否正确，需要不同的参照标注。以下竞赛链接指向相应年份，数据获取条件以归档页为准。"),
    "msk": ("骨科影像与骨龄",
        "骨龄估计以月为单位计算误差。脊柱和关节研究常按椎体、节段或具体结构分别计分。"),
    "special": ("眼科、皮肤科与口腔医学",
        "同一种病可有不同的参照标准。例如皮肤病可按病理结果核对，眼底病还可比较病灶位置和分级。"),
    "ultrasound": ("超声测量与产科影像",
        "从图像定位解剖标志后，可以直接比较角度、射血分数等临床测量值。"),
    "rt": ("放射治疗计划",
        "勾画靶区时比较边界和体积。评价剂量预测时，还要比较肿瘤与危及器官实际接受的剂量分布。"),
    "surgery": ("手术视频、机器人与术后随访",
        "手术阶段按时间段标注，器械动作可细分到一次操作。比较不同术者的表现时，宜按术者划分训练和测试资料。"),
    "ehr": ("电子病历、重症监护与预后",
        "预后模型需注明观察截止时刻和预测时限。比较脓毒症预警时，提前多久报警会改变评分。"),
    "signal": ("心电、心音与床旁监护",
        "从连续波形中检出心搏、判断整段记录的心律、决定是否报警，分别按心搏、记录和报警事件计分。"),
    "neuro": ("睡眠、神经系统与脑机接口",
        "睡眠分期按短时间窗判读，癫痫监测按发作事件计数。长程记录宜同时报告每小时误报次数。"),
    "mental": ("心理健康与认知评估",
        "语音、访谈转写与量表分数可来自同一受试者的多次访谈。纵向比较时需保留访谈时间。"),
    "rehab": ("康复、运动功能与跌倒",
        "冻结步态的起止、足跟着地时刻和多年后有无跌倒对应不同时间尺度。选择步态数据时，还要核对受试者的疾病和年龄。"),
    "activity": ("日常活动、膳食与血糖",
        "活动识别以人工记录为参照。膳食研究还可对照称重结果，血糖研究则要注明连续监测与进餐的时间关系。"),
    "public": ("公共卫生与卫生服务需求",
        "预测住院需求时，同一地区同一周的上报值可能多次修订。复现时应以预测当天能取得的数据为准，并保留预测提前量。"),
    "environment": ("环境暴露、饮水与食品卫生",
        "地面监测站和现场检查可为遥感估计及风险排序提供参照。按地点留出测试集，可以检验模型能否推广到其他社区。"),
    "evidence": ("系统综述与循证医学",
        "系统综述筛选关心漏掉了多少合格研究，也关心达到既定召回率需要阅读多少摘要。"),
    "coding": ("医学术语、编码与文本标注",
        "病历中标出疾病名称后，还需区分术语标准化与整份病历编码。前者逐处判断概念，后者为一次就诊分配一组代码。"),
    "privacy": ("多中心协作与医疗数据共享",
        "跨机构比较时需保留医院来源。合成数据研究还要检查罕见病例和小样本人群在合成后的代表性。"),
    "device": ("医疗器械设计与验证",
        "Open Knee(s) 提供建立模型所需的解剖结构与实验资料。若要检验模型预测的关节载荷是否准确，Knee Loads 挑战赛提供植入式传感器的测量值。"),
    "circuit": ("模拟电路与印制电路板设计",
        "便携式心电仪的放大器设计、供电和电路板布局可参考以下三项通用电子设计基准。"),
}
related_rows = {title: [] for title, _ in related_sections.values()}
counts = dict.fromkeys(("基准", "竞赛", "资料", "研究", "平台"), 0)
sources = set()
with (root / "related.csv").open(encoding="utf-8", newline="") as f:
    for row in csv.DictReader(f):
        if None in row or any(not v or "|" in v or "\n" in v for v in row.values()):
            raise ValueError(f"检查广义医学条目 {row}")
        title, kind, url = row["方向"], row["类型"], row["来源"]
        if title not in related_rows or kind not in counts:
            raise ValueError(f"检查广义医学分类 {title} / {kind}")
        if not url.startswith("https://") or url in sources:
            raise ValueError(f"检查来源或重复条目 {url}")
        sources.add(url)
        counts[kind] += 1
        related_rows[title].append(
            f'| [{row["名称与出处"]}]({url}) | {kind} | {row["评测任务与比较方法"]} '
            f'| {row["资料与获取方式"]} |'
        )

related = [
    "# 广义医学评测与数据资源", "",
    "[返回首页](README.md) · [临床大模型评测](CATALOG.md) · [下载 CSV](related.csv) · [检索记录](METHODS.md#biomed-search)", "",
    f"本表收录 {len(related_rows)} 个方向的 {len(sources)} 条记录，其中"
    + "、".join(f"{kind} {n} 项" for kind, n in counts.items()) + "。", "",
    "寻找可复现的任务，可先看**基准**和**竞赛**。**资料**提供标注、随访或实验测量值，"
    "**研究**报告同一条件下的比较结果，**平台**提供跨队列或跨机构的评价工具。"
    "表中列出的比较方法也包括可用这些资料开展的分析。", "",
    "| 方向 | 条目 | 方向 | 条目 |", "| --- | ---: | --- | ---: |",
]
sections = list(related_sections.items())
for i in range(0, len(sections), 2):
    cells = []
    for anchor, (title, _) in sections[i:i+2]:
        cells.extend([f"[{title}](#{anchor})", str(len(related_rows[title]))])
    related.append("| " + " | ".join(cells + [""] * (4 - len(cells))) + " |")

for anchor, (title, intro) in sections:
    if not related_rows[title]:
        raise ValueError(f"缺少条目 {title}")
    related.extend([
        "", f'<a id="{anchor}"></a>', "", f"## {title}", "", intro, "",
        "| 名称与出处 | 类型 | 评测任务与比较方法 | 资料与获取方式 |",
        "| --- | --- | --- | --- |", *related_rows[title],
    ])
related.extend([
    "", "## 收录范围", "",
    "以任务和参考资料区分条目。竞赛仅更新年份、任务未变时合列。"
    "共用部分样本但任务不同的研究分别列出，例如 Cholec80 和 CholecT50。"
    "最后一节保留三项通用电子设计基准，便于查找医学传感器的设计工具。"
    "各项的获取方式见表中最后一栏，临床大模型的数据另见[临床数据索引](DATASETS.md)。",
])
(root / "RELATED.md").write_text("\n".join(related) + "\n", encoding="utf-8")
