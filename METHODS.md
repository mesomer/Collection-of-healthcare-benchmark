# 检索范围与纳入依据

[返回首页](README.md) · [完整目录](CATALOG.md)

本轮覆盖 [2024-11-09 建库](https://github.com/mesomer/Collection-of-healthcare-benchmark/commit/4b25101)至 2026-12-29。回溯保留原有 11 项，并补充建库前仍常用的对照。范围是医学语言模型、多模态模型及其智能体，包含面向患者、临床团队和医学研究人员的任务。独立的图像分割、药物分子性质预测、仅报告模型成绩而未提供可复用评测设计的工作不纳入临床目录。

## 从候选文献到目录

1. 优先检查有数据、代码、可执行环境或明确评分协议的研究。优先选医学高影响期刊、主要 AI 与医学信息学会议，以及对中文、非英语地区或稀缺临床场景有补充价值的工作。区分主会、Findings 和研讨会。会议页面可作为收录依据。
2. 按论文标题、任务来源与版本合并同一工作。已有正式发表记录的采用正式版本。MedAgentBench v2 有 300 项新增任务，单独列出。套件和子基准可能共用样本，合计时需去重。
3. 仅有 arXiv 版本时，本轮将**单条 Semantic Scholar 记录至少 100 次引用**作为高被引门槛，不叠加不同版本。例外为 2026 年 9 月 29 日至 12 月 29 日首次提交、作者单位包括下表所列高校的工作，按研究任务归类，并标注首发日期和机构。机构由编者按医学及计算机科学研究声誉选取，未设排名门槛。
4. 引用数是 2026-12-29 检索快照，仅为部分代表作和需要引用证据的预印本记录。新近正式出版的研究无需满足引文门槛。期刊和会议年份按出版或会议年份，可能与预印本年份不同。

### 预印本核对

[HealthBench](https://arxiv.org/abs/2505.08775) 首次提交于 2025-05-13，[Semantic Scholar 单条记录](https://www.semanticscholar.org/paper/01ea7fbc2604679dd80bf6271a64dc19cc5f0390)为 658 引。模型根据已有的多轮对话续答，评分采用医生为每个病例编写的量表。

本轮近期预印本的检索时段为 2026-09-29 至 2026-12-29（含首尾）。下表的机构和首发日期取自论文第一版的作者署名与提交记录。

| 工作 | 首次提交 | 署名机构举例 | 新增评测角度 |
| --- | --- | --- | --- |
| [Auto-MD-bench](https://arxiv.org/pdf/2610.25069v1) | 2026-10-18 | 新加坡国立大学、浙江大学 | 区分度、校准误差和跨医院表现 |
| [TrialDesignBench](https://arxiv.org/pdf/2611.12640v1) | 2026-11-09 | 宾夕法尼亚大学、MD 安德森癌症中心 | 区分试验类型，比较设计判断与专家意见 |
| [WARD](https://arxiv.org/pdf/2611.29243v1) | 2026-11-22 | Carnegie Mellon University、清华大学 | 识别证据后能否及时更新患者状态并行动 |
| [MedUIGym](https://arxiv.org/pdf/2611.30983v1) | 2026-11-23 | 浙江大学 | 图形界面操作和工具调用之间的能力差距 |
| [MedDecide-Bench](https://arxiv.org/pdf/2611.39842v1) | 2026-11-29 | 佐治亚理工学院 | 准确率、概率校准和推理耗时 |
| [DiagRare-Bench](https://arxiv.org/pdf/2612.01020v1) | 2026-12-01 | 佐治亚理工学院、埃默里大学 | 比较疾病患病率与个体证据对诊断排序的影响 |
| [ClinTRACE](https://arxiv.org/pdf/2612.29148v1) | 2026-12-17 | University of Illinois Urbana-Champaign | 随证据积累修正临床判断 |
| [MedMAP](https://arxiv.org/pdf/2612.43870v1) | 2026-12-27 | 印度理工学院马德拉斯分校、Google DeepMind | 在相同隐私预算下比较各项预测结果 |

[TrialDesignBench](https://github.com/hanktang-research/TrialDesignBench) 在 NeurIPS 2026 的 WMHS 研讨会上报告，目录采用仓库第二版的试验数和参考方案。

复查 NeurIPS 2026 会议目录后，[M4Bench](https://neurips.cc/virtual/2026/poster/139625) 与 [TrialAgentBench](https://neurips.cc/virtual/2026/poster/139604) 已按会议论文收录。

## 可复查的检索记录

下列数字按数据库分别统计，同一论文可能出现在多个库中。编者按主题和摘要筛选候选文献，再查阅重点论文全文并核对项目资料。

- [Semantic Scholar](https://api.semanticscholar.org/api-docs/graph) 使用 `/graph/v1/paper/search/bulk`，按 `citationCount:desc` 取每组首批最多 1,000 条。27 组有效查询返回 16,738 条，按 paperId 去重为 13,738 条。宽检年份 2024–2026，专名回溯 2017–2026。请求限流后有三组未取得结果，分别为 patient simulation LLM、agentclinic、GMAI-MMBench，另从主题结果和正式论文核对相关条目。
- [Europe PMC](https://europepmc.org/RestfulWebService) 两组查询分别返回 967 和 201 条，按记录 ID 合并后 1,145 条。两式均追加 `AND FIRST_PDATE:[2024-11-09 TO 2026-12-29]`。
- [arXiv](https://info.arxiv.org/help/api/user-manual.html) 两组近期查询分别返回 169 和 87 条，合并后 235 条。两式均追加 `AND submittedDate:[202609290000 TO 202612292359]`，按提交日期排序。
- 另检索 [ACL Anthology](https://aclanthology.org/anthology.bib.gz)、[NeurIPS](https://neurips.cc/virtual/2026/papers.html)、[ICML](https://icml.cc/virtual/2026/papers.html)、[ICLR](https://iclr.cc/virtual/2026/papers.html) 会议目录，结合 [Crossref](https://search.crossref.org/)、出版方、GitHub 与 Hugging Face 核对。REAL-MED 论文给出的匿名入口本次返回 401，暂仅链接会议页。

### Semantic Scholar 查询词

每个短语单独检索。以下仅列有效返回组。

```text
2024–2026
medical benchmark / clinical benchmark / healthcare benchmark / EHR agent
medical agent / diagnostic dialogue / medical safety LLM
medical multimodal benchmark / clinical reasoning evaluation / biomedical benchmark
medical hallucination / healthcare agent / medical deep research / medical tool use
clinical trial matching benchmark / medical bias benchmark / medical RAG benchmark

2017–2026
healthbench / medagentbench / medagents / MedQA / MedMCQA / MedBench
CMB medical / clinical language understanding evaluation / omnimedvqa / medcalc-bench
```

### Europe PMC 查询式

```text
(TITLE:benchmark* OR TITLE:evaluat*) AND (TITLE:medical OR TITLE:clinical OR TITLE:healthcare OR TITLE:health) AND (TITLE_ABS:"large language" OR TITLE_ABS:agentic)

TITLE_ABS:benchmark* AND (TITLE_ABS:agent OR TITLE_ABS:agents) AND (TITLE:medical OR TITLE:clinical OR TITLE:healthcare OR TITLE:patient OR TITLE:diagnos*)
```

### arXiv 查询式

```text
(ti:benchmark OR ti:bench) AND (abs:clinical OR abs:medical OR abs:healthcare)

(ti:agent OR ti:agents OR ti:agentic) AND (abs:medical OR abs:clinical) AND abs:benchmark
```

## 分类依据

[Bedi 等的系统综述（JAMA）](https://doi.org/10.1001/jama.2024.21700)从医疗任务、语言处理任务、评估维度和医学专科四个方面分析了 519 项研究。[Lee 等的范围综述（npj Digital Medicine）](https://doi.org/10.1038/s41746-026-02567-9)分析了 55 项研究中数据集的构建和评价方法。

本目录借鉴两篇综述，将研究目的与评测方法分开记录。譬如，MIMIC-CDM 要求模型选择检查并作出诊疗决定，归入“诊断与治疗决策”。MedAgentBench 要求在病历系统中执行操作，归入“医疗智能体”。“医学影像与视频”和“医学音频与生理信号”便于按检查资料查找文献。以安全性或偏倚为研究对象的工作另列，如考查视觉模型可靠性的 CARES。综合评测收录跨多类任务的套件。

目录中的“评测方式”说明模型如何取得信息或完成任务。“固定输入”可包含完整的多轮对话记录。“模拟交互”指模型的提问或行动会改变后续可见的信息。出版状态只在来源栏标注。

## 多模态研究补检（2026-12-29）

在 NeurIPS 2025、2026，ICLR 2026 和 ICML 2026 的会议目录中，按检查名称和任务检索。关键词包括 radiology、X-ray、ultrasound、pathology、fundus、endoscopy、dental、medical video、visual question answering 和 grounding。另从 ACL Anthology、Scientific Data、PhysioNet 追溯医学视频定位、放射影像问答、图注和报告评价数据。

这次多模态补检增加 23 项。其中 19 项列在医学影像与视频，另有含视频试题的中医考试 TCM-Ladder、多来源儿童死因推断 CHAMPS 和两项医疗智能体研究。ReXVal 以放射科医生的错误标注为参照，检验报告评分方法。ROCOv2 提供配对的放射影像和图注。

<a id="search3"></a>

## 三轮独立补检（2026-12-29）

各轮分别生成候选清单，再按论文、评测任务及数据来源与已有条目比对。下表的候选数按各库的去重规则统计，新增数只计首次列入临床目录的评测。

| 来源 | 候选记录 | 新增 | 代表性工作 |
| --- | ---: | ---: | --- |
| Europe PMC | 451 | 14 | 指南依从性 AMEGA、模拟问诊 AMIE、超声解读 SonoBench |
| ACL Anthology | 573 | 21 | 中文临床计算 CMedCalc-Bench、多图解读 MedMultiBench、病历操作 PhysAssistBench |
| arXiv | 132 | 5 | 临床预测建模 Auto-MD-bench、罕见病鉴别诊断 DiagRare-Bench、多模态隐私保护 MedMAP |

AMIE 的文字问诊和多模态问诊分别设计了考站与评分项目，分列两项。MultiMedQA 由 2025 年的 Med-PaLM 2 论文回溯到 [2023 年原论文](https://doi.org/10.1038/s41586-023-06291-2)，只计一次。OpenScholar 只收录生物医学子集 ScholarQA-Bio。

### 第一轮　医学期刊和临床研究

Europe PMC 下列四式均追加 `AND FIRST_PDATE:[2024-11-09 TO 2026-12-29]`，分别返回 262、169、12、20 条。优先按 DOI 去重，无 DOI 时用记录 ID。第四式补查以诊断和临床推理为题的研究。

```text
TITLE_ABS:(benchmark OR dataset) AND TITLE:("large language" OR "vision-language" OR "multimodal" OR "language models") AND (JOURNAL:"Nature Medicine" OR JOURNAL:"Nature" OR JOURNAL:"Nature Communications" OR JOURNAL:"npj Digital Medicine" OR JOURNAL:"NEJM AI" OR JOURNAL:"The Lancet Digital Health" OR JOURNAL:"JAMA" OR JOURNAL:"Scientific Data")

TITLE:(benchmark* OR dataset*) AND TITLE:(radiology OR pathology OR surgery OR surgical OR diagnosis OR diagnostic OR reasoning OR "question answering" OR triage) AND TITLE_ABS:("language models" OR "VQA" OR "vision language" OR "LLM")

TITLE_ABS:(benchmark OR evaluation) AND TITLE:(patient OR documentation OR decision OR summarization OR physician OR feedback) AND TITLE_ABS:("language model" OR "large language models") AND CITED:[40 TO 100000]

(TITLE:(diagnostic OR diagnosis OR "clinical reasoning" OR "patient care" OR "primary care") AND TITLE_ABS:("language model" OR "language models" OR "conversational AI")) AND (JOURNAL:"Nature" OR JOURNAL:"Nature Medicine" OR JOURNAL:"NEJM AI" OR JOURNAL:"JAMA" OR JOURNAL:"JAMA Network Open")
```

[药物研发与医疗器械](RELATED.md)另用下式加同一日期限制，返回 84 条，选入 2 项。

```text
TITLE:(benchmark* OR challenge) AND TITLE:("drug discovery" OR "molecular generation" OR "prosthetic" OR "docking" OR "medical device" OR "surgical robot" OR "surgical video" OR "wearable" OR "molecular property")
```

### 第二轮　计算语言学会议论文

从 [ACL Anthology 书目](https://aclanthology.org/anthology.bib.gz)中提取 2024–2026 年记录，去掉标题中的 BibTeX 花括号，不区分大小写。标题须同时匹配以下两行正则表达式，按论文页面网址去重。此次新增论文均发表于 2025 或 2026 年，Findings 单独标注。

```text
bench|evaluat|dataset|corpus|assess|testbed|challenge|shared task
medical|clinical|health|patient|physician|radiolog|diagnos|hospital|surgic|EHR\b|patholog|doctor|pharma|medqa|mental health|counseling
```

### 第三轮　近期预印本

下列两式均追加 `AND submittedDate:[202609290000 TO 202612292359]`，分别返回 118 和 37 条。按 arXiv 编号去重后，核对首版日期、署名单位与会议记录。五项中有一项为研讨会报告，详见上方预印本表。

```text
(ti:bench* OR ti:evaluat*) AND (ti:EHR OR ti:patient OR ti:diagnostic OR ti:physician OR ti:healthcare OR ti:clinical OR ti:medical)

(ti:bench* OR ti:evaluat*) AND (ti:radiology OR ti:reasoning OR ti:pathology OR ti:video OR ti:imaging OR ti:surgical) AND (abs:clinical OR abs:medical)
```
