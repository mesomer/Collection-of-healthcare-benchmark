# 检索范围与纳入依据

[返回首页](README.md) · [完整目录](CATALOG.md)

本轮覆盖 [2024-11-09 建库](https://github.com/mesomer/Collection-of-healthcare-benchmark/commit/4b25101)至 2026-12-29。回溯保留原有 11 项，并补充建库前仍常用的对照。范围是医学语言模型、多模态模型及其智能体，包含面向患者、临床团队和医学研究人员的任务。独立的图像分割、药物分子性质预测、仅报告模型成绩而未提供可复用评测设计的工作不纳入临床目录。

## 从候选文献到目录

1. 优先检查有数据、代码、可执行环境或明确评分协议的研究。优先选医学高影响期刊、主要 AI 与医学信息学会议，以及对中文、非英语地区或稀缺临床场景有补充价值的工作。区分主会、Findings 和研讨会。会议页面可作为收录依据。
2. 按论文标题、任务来源与版本合并同一工作。已有正式发表记录的采用正式版本。MedAgentBench v2 有 300 项新增任务，单独列出。套件和其中的子基准可以分别检索，不能将其样本数直接相加。
3. 仅有 arXiv 版本时，本轮将**单条 Semantic Scholar 记录至少 100 次引用**作为高被引门槛，不叠加不同版本。例外为 2026 年 9 月 29 日至 12 月 29 日首次提交、作者单位包括下表所列高校的工作，按研究任务归类，并标注首发日期和机构。机构由编者按医学及计算机科学研究声誉选取，未设排名门槛。机构仅用于筛选，不能替代质量验证。
4. 引用数是 2026-12-29 检索快照，仅为部分代表作和需要引用证据的预印本记录。新近正式出版的研究无需满足引文门槛。期刊和会议年份按出版或会议年份，可能与预印本年份不同。

### 预印本核对

[HealthBench](https://arxiv.org/abs/2505.08775) 首次提交于 2025-05-13，[Semantic Scholar 单条记录](https://www.semanticscholar.org/paper/01ea7fbc2604679dd80bf6271a64dc19cc5f0390)为 658 引。它提供多轮上下文，模型生成待评回复，评分依据为医生撰写的逐例量表。它不能直接测出模型能否通过不断追问获得缺失病史。

本轮近期预印本的检索时段为 2026-09-29 至 2026-12-29（含首尾）。以下依据均为论文 v1 首页作者署名及提交记录。未用后续修订日期替代首发日期。

| 工作 | 首次提交 | 署名机构举例 | 新增评测角度 |
| --- | --- | --- | --- |
| [WARD](https://arxiv.org/pdf/2611.29243v1) | 2026-11-22 | Carnegie Mellon University、清华大学 | 识别证据后能否及时更新患者状态并行动 |
| [MedUIGym](https://arxiv.org/pdf/2611.30983v1) | 2026-11-23 | 浙江大学 | 图形界面操作和工具调用之间的能力差距 |
| [ClinTRACE](https://arxiv.org/pdf/2612.29148v1) | 2026-12-17 | University of Illinois Urbana-Champaign | 随证据积累修正临床判断 |

复查 NeurIPS 2026 会议目录后，[M4Bench](https://neurips.cc/virtual/2026/poster/139625) 与 [TrialAgentBench](https://neurips.cc/virtual/2026/poster/139604) 已按会议论文收录。

## 可复查的检索记录

下列数字是检索接口返回的候选规模，包含大量无关结果。各库之间存在重复，未逐篇阅读全文。本目录经过选题、摘要筛选、重点论文和资源核对，未按系统综述的要求进行双人独立筛选。

- [Semantic Scholar](https://api.semanticscholar.org/api-docs/graph) 使用 `/graph/v1/paper/search/bulk`，按 `citationCount:desc` 取每组首批最多 1,000 条。27 组有效查询返回 16,738 条，按 paperId 去重为 13,738 条。宽检年份 2024–2026，专名回溯 2017–2026。请求限流后有三组未取得结果，分别为 patient simulation LLM、agentclinic、GMAI-MMBench，另从主题结果和正式论文核对相关条目。
- [Europe PMC](https://europepmc.org/RestfulWebService) 两组查询分别返回 967 和 201 条，按记录 ID 合并后 1,145 条。两式均追加 `AND FIRST_PDATE:[2024-11-09 TO 2026-12-29]`。
- [arXiv](https://info.arxiv.org/help/api/user-manual.html) 两组近期查询分别返回 169 和 87 条，合并后 235 条。两式均追加 `AND submittedDate:[202609290000 TO 202612292359]`，按提交日期排序。
- 另检索 [ACL Anthology](https://aclanthology.org/anthology.bib.gz)、[NeurIPS](https://neurips.cc/virtual/2026/papers.html)、[ICML](https://icml.cc/virtual/2026/papers.html)、[ICLR](https://iclr.cc/virtual/2026/papers.html) 会议目录，结合 [Crossref](https://search.crossref.org/)、出版方、GitHub 与 Hugging Face 核对。部分出版方阻止自动读取，保留可交叉核实的 DOI 或会议记录。未逐项安装运行或审计许可。REAL-MED 论文给出的匿名入口本次返回 401，暂仅链接会议页。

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

本轮增加 23 项。其中 19 项列在医学影像与视频，另有含视频试题的中医考试 TCM-Ladder、多来源儿童死因推断 CHAMPS 和两项医疗智能体研究。ReXVal 用来检验报告评分方法，不要求模型直接阅片。ROCOv2 是可用于图注评测的配对语料，未规定统一的评分方法。
