# 医学大模型评测目录

[分类索引](README.md) · [数据集](DATASETS.md) · [CSV](benchmarks.csv) · [检索与纳入依据](METHODS.md)

按主要用途归类，每个版本只列一次。规模按论文口径，可能与当前下载版本不同。“指标与比较方法”列出可供比较的指标，原论文未必全部采用。仅部分论文附有检索时的引用次数。

资源栏链接至代码库、数据页或项目主页。部分数据须另行申请，使用前请核对许可。“待核”表示暂未确认资源地址。

- [综合评测](#g1)（7）
- [医学考试](#g2)（6）
- [文献检索与循证问答](#g3)（4）
- [病历分析与临床信息提取](#g4)（8）
- [诊断与治疗决策](#g5)（13）
- [问诊与临床技能考核](#g6)（8）
- [健康咨询与患者教育](#g7)（6）
- [医疗智能体](#g8)（12）
- [医学影像与视频](#g9)（24）
- [医学音频与生理信号](#g10)（3）
- [医疗安全与偏倚](#g11)（9）

<a id="g1"></a>

## 综合评测

| 名称 · 评测方式 | 评测内容 | 指标与比较方法 | 论文与引用 | 项目与数据 |
| --- | --- | --- | --- | --- |
| <a id="b-d001"></a>**MedHELM** · 多任务 | 37 项评估覆盖临床工作分类，部分任务依赖受限数据 | 各项任务得分及可评测的任务数 | [Nature Medicine 2026](https://doi.org/10.1038/s41591-025-04151-2) · [引 153](https://www.semanticscholar.org/paper/577837e229fda0b1bd0a5ad077740060080b6f63) | [仓库](https://github.com/som-shahlab/medhelm)<br>[数据·混合](DATASETS.md#d001)<br>[MedHELM 非公开子集](DATASETS.md#private) |
| <a id="b-d002"></a>**Medmarks** · 多任务 | 30 个基准，含抽取、计算、开放推理 | 分列确定性评分与模型裁判结果 | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/139434) | [仓库](https://github.com/MedARC-AI/medmarks)<br>[数据·混合](DATASETS.md#d002)<br>[MedQA](DATASETS.md#d008)<br>[MedMCQA](DATASETS.md#d009)<br>[MedXpertQA](DATASETS.md#d012)<br>[PubMedQA](DATASETS.md#d014)<br>[MedCalc-Bench](DATASETS.md#d026)<br>[HealthBench](DATASETS.md#d047)<br>[MEDEC](DATASETS.md#d092)<br>[MedHallu](DATASETS.md#d093) |
| <a id="b-d003"></a>**MedBench（Liu 等）** · 多任务 | 中文，论文版 43 个专科、300,901 题，含公开和自建集 | 按版本报告客观题、生成与抽取结果 | [BDMA 2024](https://doi.org/10.26599/bdma.2024.9020044) | [项目页](https://medbench.opencompass.org.cn/)<br>[数据·混合](DATASETS.md#d003) |
| <a id="b-d004"></a>**CMB** · 多任务 | 中文 CMB-Exam 职业考试与 CMB-Clin 复杂病例 | 分别报告笔试成绩和病例分析成绩 | [NAACL 2024](https://aclanthology.org/2024.naacl-long.343/) | [仓库](https://github.com/FreedomIntelligence/CMB)<br>[数据·公开](DATASETS.md#d004) |
| <a id="b-d005"></a>**CliMedBench** · 多任务 | 中文临床场景，33,735 题、14 项核心能力 | 正确性、幻觉与一致性 | [EMNLP 2024](https://aclanthology.org/2024.emnlp-main.480/) | [仓库](https://github.com/Optifine-TAT/CliMedBench)<br>[数据·待核](DATASETS.md#d005) |
| <a id="b-d006"></a>**MultiMedEval** · 多任务 | 23 个数据集，跨视觉问答、分类、报告生成等任务 | 固定子集与提示模板，分模态报告 | [MIDL 2024](https://proceedings.mlr.press/v250/royer24a.html) | [仓库](https://github.com/corentin-ryr/MultiMedEval)<br>[数据·混合](DATASETS.md#d006) |
| <a id="b-d007"></a>**JMedBench** · 多任务 | 日语生物医学任务集合 | 比较日语原题与译题 | [COLING 2025](https://aclanthology.org/2025.coling-main.395/) | [仓库](https://github.com/nii-nlp/med-eval)<br>[数据·公开](DATASETS.md#d007) |

<a id="g2"></a>

## 医学考试

| 名称 · 评测方式 | 评测内容 | 指标与比较方法 | 论文与引用 | 项目与数据 |
| --- | --- | --- | --- | --- |
| <a id="b-d008"></a>**MedQA** · 固定输入 | 美国、中国大陆及台湾地区医师考试 | 注明语言、选项数和测试划分 | [Applied Sciences 2021](https://doi.org/10.3390/app11146421) | [仓库](https://github.com/jind11/MedQA)<br>[数据·公开](DATASETS.md#d008) |
| <a id="b-d009"></a>**MedMCQA** · 固定输入 | 印度研究生入学医学考试，21 学科、约 19.3 万题 | 按学科报告准确率 | [CHIL 2022](https://proceedings.mlr.press/v174/pal22a.html) | [项目页](https://medmcqa.github.io/)<br>[数据·公开](DATASETS.md#d009) |
| <a id="b-d010"></a>**MMedBench** · 固定输入 | 6 种语言的医学选择题及答案解释 | 各语种的正确率和答案解释质量 | [Nature Communications 2024](https://doi.org/10.1038/s41467-024-52417-z) | [数据页](https://huggingface.co/datasets/Henrychur/MMedBench)<br>[数据·公开](DATASETS.md#d010) |
| <a id="b-d011"></a>**AfriMed-QA** · 固定输入 | 非洲多国医学院参与，论文约 1.5 万题，含开放题 | 按地区、题型与专科比较 | [ACL 2025](https://aclanthology.org/2025.acl-long.96/) | [数据页](https://huggingface.co/datasets/intronhealth/afrimedqa_v2)<br>[数据·受限](DATASETS.md#d011) |
| <a id="b-d012"></a>**MedXpertQA** · 固定输入 | 4,460 道专家级问题，含纯文本题和图文题 | 文本题、图文题和推理子集的正确率 | [ICML 2025](https://icml.cc/virtual/2025/poster/45718) · [引 335](https://www.semanticscholar.org/paper/ccf92ec10b578411bb0c4950fc4e747bed31c17d) | [仓库](https://github.com/TsinghuaC3I/MedXpertQA)<br>[数据·公开](DATASETS.md#d012) |
| <a id="b-d013"></a>**TCM-Ladder** · 固定输入 | 中医基础、诊断、方剂及临床各科，逾 5.2 万题，含文字、图像和视频 | 按学科和题型比较，单列含图像或视频的试题 | [NeurIPS 2025](https://neurips.cc/virtual/2025/poster/121579) | [仓库](https://github.com/orangeshushu/TCM-Ladder)<br>[数据·公开](DATASETS.md#d013) |

<a id="g3"></a>

## 文献检索与循证问答

| 名称 · 评测方式 | 评测内容 | 指标与比较方法 | 论文与引用 | 项目与数据 |
| --- | --- | --- | --- | --- |
| <a id="b-d014"></a>**PubMedQA** · 固定输入 | 给定摘要判断是、否或不确定，PQA-L 仅 1,000 条人工标注 | 准确率、宏 F1，不能据此推断检索能力 | [EMNLP-IJCNLP 2019](https://aclanthology.org/D19-1259/) | [项目页](https://pubmedqa.github.io/)<br>[数据·公开](DATASETS.md#d014) |
| <a id="b-d015"></a>**MIRAGE** · 检索 | 汇集 5 套医学问答的 7,663 题，对比检索增强配置 | 固定生成器，对比无检索与不同语料库 | [Findings ACL 2024](https://aclanthology.org/2024.findings-acl.372/) · [引 839](https://www.semanticscholar.org/paper/b798cf6af813638fab09a8af6ad0f3df6c241485) | [仓库](https://github.com/Teddy-XiongGZ/MIRAGE)<br>[数据·公开](DATASETS.md#d015)<br>[MedQA](DATASETS.md#d008)<br>[MedMCQA](DATASETS.md#d009)<br>[PubMedQA](DATASETS.md#d014) |
| <a id="b-d016"></a>**M3Retrieve** · 检索 | 跨医学领域的多模态检索 | 按查询和目标模态报告 Recall@k | [EMNLP 2025](https://aclanthology.org/2025.emnlp-main.771/) | [仓库](https://github.com/AkashGhosh/M3Retrieve)<br>[数据·混合](DATASETS.md#d016) |
| <a id="b-d017"></a>**MedHEB** · 检索 | 54 个数据集，107 项异构临床证据检索任务 | 同分布和跨分布检索结果，按证据粒度比较 | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/139097) | [仓库](https://github.com/ziz-797/MedHEB)<br>[数据·混合](DATASETS.md#d017)<br>[MIMIC-CXR](DATASETS.md#cxr) |

<a id="g4"></a>

## 病历分析与临床信息提取

| 名称 · 评测方式 | 评测内容 | 指标与比较方法 | 论文与引用 | 项目与数据 |
| --- | --- | --- | --- | --- |
| <a id="b-d018"></a>**CLUE（临床版）** · 多任务 | 6 项任务，含出院记录问答、编码、摘要和推断，部分基于 MIMIC | 分别报告编码 F1、摘要质量、长文准确率 | [GEM Workshop 2025](https://aclanthology.org/2025.gem-1.5/) | [仓库](https://github.com/TIO-IKIM/CLUE)<br>[数据·混合](DATASETS.md#d018)<br>[MIMIC-IV](DATASETS.md#mimic4)<br>[MIMIC-IV-Note](DATASETS.md#notes) |
| <a id="b-d019"></a>**BRIDGE** · 多任务 | 9 种语言、59 个来源、87 项任务，仅列 BRIDGE-Open 子集，需登录并申请访问 | 各语言、数据来源和任务的成绩 | [Nature Biomedical Engineering 2026](https://doi.org/10.1038/s41551-026-01719-2) | [数据页](https://huggingface.co/datasets/YLab-Open/BRIDGE-Open)<br>[数据·受限](DATASETS.md#d019) |
| <a id="b-d020"></a>**DRAGON** · 固定输入 | 荷兰 5 个中心的 28,824 份报告，28 项临床 NLP 任务 | 以挑战赛协议分任务评分 | [npj Digital Medicine 2025](https://doi.org/10.1038/s41746-025-01626-x) | [仓库](https://github.com/DIAGNijmegen/dragon_eval)<br>[数据·平台](DATASETS.md#d020) |
| <a id="b-d021"></a>**CBLUE** · 固定输入 | 中文实体、关系、术语标准化等 8 项任务 | 按任务报告 F1 或准确率 | [ACL 2022](https://aclanthology.org/2022.acl-long.544/) | [仓库](https://github.com/CBLUEbenchmark/CBLUE)<br>[数据·受限](DATASETS.md#d021) |
| <a id="b-d022"></a>**MedOdyssey** · 固定输入 | 10 个数据集，最长 200K token 医学上下文 | 比较不同篇幅、证据位置和任务的表现 | [Findings NAACL 2025](https://aclanthology.org/2025.findings-naacl.3/) | [仓库](https://github.com/JOHNNY-fans/MedOdyssey)<br>[数据·公开](DATASETS.md#d022) |
| <a id="b-d023"></a>**EHRNote-ChatQA** · 多轮问答 | MIMIC-IV 出院小结，967 组患者级多轮样本，每组 1–5 份记录 | 分别验证答案与支持证据 | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/139551) | [仓库](https://github.com/ji-youn-kim/EHRNote-ChatQA)<br>[数据·受限](DATASETS.md#d023)<br>[MIMIC-IV-Note](DATASETS.md#notes) |
| <a id="b-d024"></a>**EHR-ChatQA** · 工具调用 | 向模拟用户澄清需求、核对数据库中的实际取值并执行 SQL | 分别统计追加条件和更改查询目标后的执行正确率 | [ICLR 2026](https://iclr.cc/virtual/2026/poster/10008072) | [仓库](https://github.com/glee4810/EHR-ChatQA)<br>[数据·混合](DATASETS.md#d024) |
| <a id="b-d025"></a>**M4Bench** · 工具调用 | MIMIC-IV 和 eICU 上 28 个临床变量推导任务、15 个任务族 | 比较不同详略的变量定义对计算结果的影响 | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/139625) | [仓库](https://github.com/hannesill/m4)<br>[数据·受限](DATASETS.md#d025)<br>[MIMIC-IV](DATASETS.md#mimic4)<br>[eICU-CRD](DATASETS.md#eicu) |

<a id="g5"></a>

## 诊断与治疗决策

| 名称 · 评测方式 | 评测内容 | 指标与比较方法 | 论文与引用 | 项目与数据 |
| --- | --- | --- | --- | --- |
| <a id="b-d026"></a>**MedCalc-Bench** · 固定输入 | 55 种临床计算器，逾千条人工审核样例 | 按数值容差评分，另查变量、单位与公式 | [NeurIPS 2024](https://proceedings.neurips.cc/paper_files/paper/2024/hash/99e81750f3fdfcaf9613db2dbf4bd623-Abstract-Datasets_and_Benchmarks_Track.html) | [仓库](https://github.com/ncbi-nlp/MedCalc-Bench)<br>[数据·公开](DATASETS.md#d026) |
| <a id="b-d027"></a>**DiagnosisArena** · 固定输入 | 1,113 组病例与诊断，覆盖 28 个专科 | 诊断匹配，按专科和病例时间分层 | [Findings ACL 2026](https://aclanthology.org/2026.findings-acl.151/) | [仓库](https://github.com/SPIRAL-MED/DiagnosisArena)<br>[数据·公开](DATASETS.md#d027) |
| <a id="b-d028"></a>**LiveClin** · 固定输入 | 论文版 1,407 份病例、6,605 题，覆盖多阶段诊疗 | 逐题与整例正确率，记录题库截止日期 | [ICLR 2026](https://iclr.cc/virtual/2026/poster/10010725) | [仓库](https://github.com/AQ-MedAI/LiveClin)<br>[数据·公开](DATASETS.md#d028) |
| <a id="b-d029"></a>**GPBench** · 固定输入 | 以全科医生实际职责组织临床胜任力评测 | 各项全科诊疗能力的得分 | [Nature Communications 2026](https://doi.org/10.1038/s41467-026-71622-6) | [仓库](https://github.com/AIPrimaryCare/gpbench_code)<br>[数据·受限](DATASETS.md#d029) |
| <a id="b-d030"></a>**ClinicalBench** · 固定输入 | 结构化临床预测，比较通用、医学模型与传统机器学习 | 同一划分比较区分度与校准 | [KDD 2026](https://doi.org/10.1145/3770855.3818831) | [项目页](https://clinicalbench.github.io/)<br>[数据·受限](DATASETS.md#d030)<br>[MIMIC-III](DATASETS.md#mimic3)<br>[MIMIC-IV](DATASETS.md#mimic4) |
| <a id="b-d031"></a>**LLMEval-Med** · 固定输入 | 2,996 道来自临床实践的问题，医生参与验证 | 分别核查自动评分和医生判断 | [Findings EMNLP 2025](https://aclanthology.org/2025.findings-emnlp.263/) | [仓库](https://github.com/llmeval/LLMEval-Med)<br>[数据·公开](DATASETS.md#d031) |
| <a id="b-d032"></a>**MIMIC-CDM** · 模拟交互 | 2,400 例真实患者记录、4 类腹部疾病，主动获取检查信息 | 诊断、治疗、指南依从性与多余检查 | [Nature Medicine 2024](https://doi.org/10.1038/s41591-024-03097-1) | [仓库](https://github.com/paulhager/MIMIC-Clinical-Decision-Making-Framework)<br>[数据·受限](DATASETS.md#d032)<br>[MIMIC-IV](DATASETS.md#mimic4) |
| <a id="b-d033"></a>**LongMedBench** · 纵向病例 | 335 名患者的 MIMIC-IV 跨住院记录，模拟多次就诊与长期记忆 | 按就诊跨度评估信息保留及决策变化 | [MICCAI 2026](https://doi.org/10.1007/978-3-032-38470-6_15) | [仓库](https://github.com/C-1995-O1-HALE-POPP/LongMedBench)<br>[数据·受限](DATASETS.md#d033)<br>[MIMIC-IV](DATASETS.md#mimic4)<br>[MIMIC-IV-Note](DATASETS.md#notes) |
| <a id="b-d034"></a>**MTBBench** · 纵向病例 | 模拟分子肿瘤委员会，按时间整合影像、检验及基因组信息 | 逐阶段核对诊断与预后判断 | [NeurIPS 2025](https://neurips.cc/virtual/2025/poster/121563) | [仓库](https://github.com/bunnelab/MTBBench)<br>[数据·混合](DATASETS.md#d034) |
| <a id="b-d035"></a>**DDx-TRACE** · 模拟交互 | 211 例神经影像病例，在检查结果尚不完整时逐步更新鉴别诊断 | 观察过早定论、置信度更新与检查成本 | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/139550) | [仓库](https://github.com/JakobShen/DDx-TRACE)<br>[数据·公开](DATASETS.md#d035) |
| <a id="b-d036"></a>**WARD** · 纵向病例、模拟交互 | 40 条纵向病程、240 个检查点、4,560 项任务，另有工具调用任务 | 区分证据识别、病情判断和处置错误 | [arXiv 2026 · 清华大学、CMU 等 · 11-22](https://arxiv.org/abs/2611.29243) | [仓库](https://github.com/Dingsuper-creator/WARD)<br>[数据·公开](DATASETS.md#d036) |
| <a id="b-d037"></a>**ClinTRACE** · 纵向病例 | 1,464 个 VMR 病例、84,044 个推理步骤，另留 184 例非公开评测 | 逐阶段核对鉴别诊断和下一步处置建议 | [arXiv 2026 · UIUC 等 · 12-17](https://arxiv.org/abs/2612.29148) | [项目页](https://fairhealth.github.io/clintrace/)<br>[数据·受限](DATASETS.md#d037)<br>[ClinTRACE RLR](DATASETS.md#rlr) |
| <a id="b-d038"></a>**CHAMPS 死因推断** · 固定输入 | 南亚及撒哈拉以南非洲九国儿童死亡资料，包括照护者叙述、问卷与死后检查 | 逐项加入不同来源的资料，比较各类死因的识别率 | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/139715) | [仓库](https://github.com/uw-codaproject/champs-cod-benchmark)<br>[数据·受限](DATASETS.md#d038) |

<a id="g6"></a>

## 问诊与临床技能考核

| 名称 · 评测方式 | 评测内容 | 指标与比较方法 | 论文与引用 | 项目与数据 |
| --- | --- | --- | --- | --- |
| <a id="b-d039"></a>**MedQA-CS** · 固定输入 | 模拟客观结构化临床考试，分别扮演医学生和考官 | 考站技能得分与考官一致性 | [EACL 2026](https://aclanthology.org/2026.eacl-long.292/) | [仓库](https://github.com/bio-nlp/MedQA-CS)<br>[数据·公开](DATASETS.md#d039) |
| <a id="b-d040"></a>**CRAFT-MD** · 模拟交互 | 12 个专科，将病历摘要转为模拟患者对话 | 配对比较完整病史与自行问诊的诊断差距 | [Nature Medicine 2025](https://doi.org/10.1038/s41591-024-03328-5) · [引 330](https://www.semanticscholar.org/paper/597f3cc7c41ba1da58624f79771b26a5fd8de1ba) | [仓库](https://github.com/rajpurkarlab/craft-md)<br>[数据·混合](DATASETS.md#d040)<br>[MedQA](DATASETS.md#d008) |
| <a id="b-d041"></a>**MediQ** · 模拟交互 | 初始信息不足，选择追问或作答 | 诊断准确率与追问轮数的关系 | [NeurIPS 2024](https://proceedings.neurips.cc/paper_files/paper/2024/hash/32b80425554e081204e5988ab1c97e9a-Abstract-Conference.html) · [引 284](https://www.semanticscholar.org/paper/2a9a2e0e3cc82e8277d9daf824ac5ea6d6584b6f) | [仓库](https://github.com/stellalisy/mediQ)<br>[数据·公开](DATASETS.md#d041) |
| <a id="b-d042"></a>**AgentClinic** · 模拟交互 | 模拟患者、检查工具及多模态证据，9 专科、7 种语言 | 诊断正确率、信息获取成本和语言差距 | [npj Digital Medicine 2026](https://doi.org/10.1038/s41746-026-02674-7) · [引 115](https://www.semanticscholar.org/paper/c3002e13d993019503065e11d1e169c9602e7629) | [仓库](https://github.com/SamuelSchmidgall/AgentClinic)<br>[数据·混合](DATASETS.md#d042)<br>[MedQA](DATASETS.md#d008)<br>[MIMIC-IV](DATASETS.md#mimic4) |
| <a id="b-d043"></a>**AI Hospital** · 模拟交互 | 医生与患者、检查员等角色交互 | 病史采集、检查、诊断与治疗建议分项评分 | [COLING 2025](https://aclanthology.org/2025.coling-main.680/) | [仓库](https://github.com/LibertFan/AI_Hospital)<br>[数据·公开](DATASETS.md#d043) |
| <a id="b-d044"></a>**3MDBench** · 模拟交互 | 2,996 个图文远程医疗病例，模拟患者不同性格 | 诊断 F1 与对话质量 | [EMNLP 2025](https://aclanthology.org/2025.emnlp-main.1353/) | [仓库](https://github.com/univanxx/3mdbench)<br>[数据·公开](DATASETS.md#d044) |
| <a id="b-d045"></a>**ClinMAS** · 模拟交互 | 知识图谱动态构造病例，模拟医生问诊、患者回答和考官评分 | 诊断质量量表与问诊效率 | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/139102) | [仓库](https://github.com/HICAI-ZJU/ClinMAS)<br>[数据·待核](DATASETS.md#d045) |
| <a id="b-d046"></a>**PsyHospital** · 模拟交互 | 基于 1,193 份脱敏精神科病例，模拟 SOAP 流程 | 分列访谈、检查、评估与治疗计划 | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/149637) | [仓库](https://github.com/Nomothings/PsyHospital)<br>[数据·受限](DATASETS.md#d046) |

<a id="g7"></a>

## 健康咨询与患者教育

| 名称 · 评测方式 | 评测内容 | 指标与比较方法 | 论文与引用 | 项目与数据 |
| --- | --- | --- | --- | --- |
| <a id="b-d047"></a>**HealthBench** · 固定输入 | 5,000 段对话，262 名医生参与，48,562 条评分标准 | 按病例评分，另列 Hard 和 Consensus 子集的成绩 | [arXiv 2025](https://arxiv.org/abs/2505.08775) · [引 658](https://www.semanticscholar.org/paper/01ea7fbc2604679dd80bf6271a64dc19cc5f0390) | [仓库](https://github.com/openai/simple-evals/blob/main/healthbench_eval.py)<br>[数据·公开](DATASETS.md#d047) |
| <a id="b-d048"></a>**LiveQA Medical** · 固定输入 | 真实消费者健康咨询 | 回答相关性、完整性和正确性 | [TREC 2017](https://trec.nist.gov/pubs/trec26/papers/Overview-QA.pdf) | [仓库](https://github.com/abachaa/LiveQA_MedicalTask_TREC2017)<br>[数据·公开](DATASETS.md#d048) |
| <a id="b-d049"></a>**MedicationQA** · 固定输入 | 消费者用药咨询与可信来源 | 核对药物、问题意图与证据 | [MEDINFO 2019](https://doi.org/10.3233/SHTI190176) | [仓库](https://github.com/abachaa/Medication_QA_MedInfo2019)<br>[数据·公开](DATASETS.md#d049) |
| <a id="b-d050"></a>**HELPMed** · 随机对照试验 | 1,298 名参与者在 10 个场景下使用或不使用模型辅助 | 参与者能否识别疾病并判断就医紧迫性 | [Nature Medicine 2026](https://doi.org/10.1038/s41591-025-04074-y) | [仓库](https://github.com/am-bean/HELPMed)<br>[数据·公开](DATASETS.md#d050) |
| <a id="b-d051"></a>**DischargeSim** · 模拟交互 | 模拟出院后患者教育，考察个性化解释 | 患者理解程度、关键信息遗漏与沟通成本 | [EMNLP 2025](https://aclanthology.org/2025.emnlp-main.546/) | [仓库](https://github.com/michaels6060/DischargeSim)<br>[数据·受限](DATASETS.md#d051)<br>[MIMIC-IV](DATASETS.md#mimic4) |
| <a id="b-d052"></a>**CounselBench** · 多任务 | 100 名精神卫生专业人员参与，含 2,000 条专家评估及对抗压力测试 | 高危情境的识别与心理支持是否恰当 | [ICLR 2026](https://iclr.cc/virtual/2026/poster/10011208) | [仓库](https://github.com/llm-eval-mental-health/CounselBench)<br>[数据·公开](DATASETS.md#d052) |

<a id="g8"></a>

## 医疗智能体

| 名称 · 评测方式 | 评测内容 | 指标与比较方法 | 论文与引用 | 项目与数据 |
| --- | --- | --- | --- | --- |
| <a id="b-d053"></a>**MedAgentGym** · 工具调用 | 12 类真实生物医学数据分析场景，沙箱内编写并运行代码 | 执行结果正确率、重试与资源消耗 | [ICLR 2026](https://iclr.cc/virtual/2026/poster/10007894) | [仓库](https://github.com/wshi83/MedAgentGym)<br>[数据·混合](DATASETS.md#d053)<br>[MIMIC-III](DATASETS.md#mimic3)<br>[eICU-CRD](DATASETS.md#eicu) |
| <a id="b-d054"></a>**MedAgentBench** · 工具调用 | 虚拟 FHIR 病历，100 名患者、10 类共 300 个任务，含查询与写入 | 区分读写成功率，复核患者、剂量与多余写入 | [NEJM AI 2025](https://doi.org/10.1056/AIdbp2500144) · [引 194](https://www.semanticscholar.org/paper/7407f752cf650dbe0a7714d6eb9b8d584e73587a) | [仓库](https://github.com/stanfordmlgroup/MedAgentBench)<br>[数据·公开](DATASETS.md#d054) |
| <a id="b-d055"></a>**MedAgentBench v2** · 工具调用 | 新增 300 项多步任务，引入工具改造和失败记忆实验 | 新旧任务分别计分，测试病例之间清空记忆 | [PSB 2026](https://doi.org/10.1142/9789819824755_0025) | [仓库](https://github.com/ericoericochen/medagentbenchv2)<br>[数据·公开](DATASETS.md#d055) |
| <a id="b-d056"></a>**MedAgentBoard** · 多任务 | 问答、通俗摘要、病历预测及流程自动化，比较单模型、多智能体与传统方法 | 相同预算下的任务得分与耗时 | [NeurIPS 2025](https://neurips.cc/virtual/2025/poster/121792) | [项目页](https://medagentboard.netlify.app/)<br>[数据·混合](DATASETS.md#d056)<br>[MIMIC-IV](DATASETS.md#mimic4) |
| <a id="b-d057"></a>**MedicalAgentsBench** · 多智能体对照 | 862 道复杂临床问题，比较模型内部推理和外部多智能体协作 | 同一基础模型单独作答与协作作答的分差 | [Patterns 2026](https://doi.org/10.1016/j.patter.2026.101610) | [仓库](https://github.com/gersteinlab/MedicalAgentsBench)<br>[数据·公开](DATASETS.md#d057) |
| <a id="b-d058"></a>**MedMemoryBench** · 纵向病例 | 约 2,000 次模拟会话、1.6 万轮对话，在交谈过程中测试记忆 | 既往信息的回忆和更新、患者资料混淆率 | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/139145) | [仓库](https://github.com/AQ-MedAI/MedMemoryBench)<br>[数据·公开](DATASETS.md#d058) |
| <a id="b-d059"></a>**MedEvoEval** · 模拟交互 | 模拟门诊，按检查项目提供结果，评估前次病例对后续决策的影响 | 比较是否保留既往经验对诊疗过程及结果的影响 | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/139548) | [仓库](https://github.com/huihuihenqiang/MedEvoEval)<br>[数据·待核](DATASETS.md#d059) |
| <a id="b-d060"></a>**REAL-MED** · 工作模拟 | 405 项专家设计的临床支持、患者管理、药事等工作 | 工作成果能否直接使用，有无遗漏 | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/139773) | 待核<br>[数据·待核](DATASETS.md#d060) |
| <a id="b-d061"></a>**MedUIGym** · 工具调用 | 17 个来源、15,739 个任务，使用病历截图和键鼠操作 | 比较同一任务用图形界面和直接调用工具的成功率 | [arXiv 2026 · 浙江大学 · 11-23](https://arxiv.org/abs/2611.30983) | [仓库](https://github.com/yitong-qiao/MedUIGym)<br>[数据·混合](DATASETS.md#d061)<br>[MIMIC-IV](DATASETS.md#mimic4) |
| <a id="b-d062"></a>**TrialAgentBench** · 工作模拟 | 近 3,500 个任务，覆盖单项临床试验分析至多阶段开发决策 | 按任务复杂度和错误后果分层 | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/139604) | [仓库](https://github.com/BradSegal/TrialAgentBench)<br>[数据·公开](DATASETS.md#d062) |
| <a id="b-d063"></a>**PhysicianBench** · 工具调用 | 将全科与专科会诊改编为 100 项电子病历任务，设 670 个评分点 | 整例完成率及处方、文书等环节的错误率 | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/139788) | [项目页](https://healthrex.github.io/PhysicianBench/)<br>[数据·受限](DATASETS.md#d063) |
| <a id="b-d064"></a>**χ-Bench** · 模拟交互 | 在 20 个模拟应用中申请医保预授权、审核医疗服务使用情况并协调患者照护 | 流程完成率、违反保险规定及交接遗漏的次数 | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/139361) | [仓库](https://github.com/actava-ai/chi-bench)<br>[数据·公开](DATASETS.md#d064) |

<a id="g9"></a>

## 医学影像与视频

| 名称 · 评测方式 | 评测内容 | 指标与比较方法 | 论文与引用 | 项目与数据 |
| --- | --- | --- | --- | --- |
| <a id="b-d065"></a>**MedFlowBench** · 工具调用 | 在 3D Slicer、QuPath 等阅片环境中浏览完整检查并提交证据 | 分别检查答案、关键切片和空间坐标 | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/139506) | [仓库](https://github.com/JakobShen/Med_Flow_Bench)<br>[数据·混合](DATASETS.md#d065) |
| <a id="b-d066"></a>**GMAI-MMBench** · 固定输入 | 284 个来源、38 种模态、18 类任务 | 分模态与专科报告单选和多选结果 | [NeurIPS 2024](https://proceedings.neurips.cc/paper_files/paper/2024/hash/ab7e02fd60e47e2a379d567f6b54f04e-Abstract-Datasets_and_Benchmarks_Track.html) | [项目页](https://uni-medical.github.io/GMAI-MMBench.github.io/)<br>[数据·受限](DATASETS.md#d066) |
| <a id="b-d067"></a>**OmniMedVQA** · 固定输入 | 73 个数据集、12 种模态，127,995 个图像问答对 | 模态识别、部位识别、病变判断与分级的正确率 | [CVPR 2024](https://openaccess.thecvf.com/content/CVPR2024/html/Hu_OmniMedVQA_A_New_Large-Scale_Comprehensive_Evaluation_Benchmark_for_Medical_LVLM_CVPR_2024_paper.html) | [数据页](https://huggingface.co/datasets/foreverbeliever/OmniMedVQA)<br>[数据·混合](DATASETS.md#d067) |
| <a id="b-d068"></a>**ChestAgentBench** · 固定输入 | MedRAX 论文中的 2,500 个胸片问题，覆盖 7 类 | 各类问题的正确率及停用工具后的变化 | [ICML 2025](https://icml.cc/virtual/2025/poster/45678) | [仓库](https://github.com/bowang-lab/MedRAX)<br>[数据·公开](DATASETS.md#d068) |
| <a id="b-d069"></a>**DrVD-Bench** · 固定输入 | 7,789 个图文问题，按医生影像诊断过程拆解 | 影像征象识别与临床判断的准确性 | [NeurIPS 2025](https://neurips.cc/virtual/2025/poster/121523) | [数据页](https://huggingface.co/datasets/jerry1565/DrVD-Bench)<br>[数据·受限](DATASETS.md#d069) |
| <a id="b-d070"></a>**VQA-RAD** · 固定输入 | 临床人员根据放射影像提出问题并撰写参考答案 | 开放题和封闭题的正确率 | [Scientific Data 2018](https://doi.org/10.1038/sdata.2018.251) | [数据页](https://osf.io/89kps/)<br>[数据·公开](DATASETS.md#d070) |
| <a id="b-d071"></a>**SLAKE** · 固定输入 | 642 张放射影像，14,028 对中英文问答，附区域标注与知识图谱 | 比较仅凭图像即可回答的问题与需要医学知识的问题 | [ISBI 2021](https://www.med-vqa.com/slake/) | [数据页](https://huggingface.co/datasets/BoKelvin/SLAKE)<br>[数据·公开](DATASETS.md#d071) |
| <a id="b-d072"></a>**ROCOv2** · 固定输入 | 从开放获取论文中整理的 79,789 张放射影像，附图注和医学概念 | 图注中的医学概念召回率，按检查类型比较 | [Scientific Data 2024](https://doi.org/10.1038/s41597-024-03496-6) | [数据页](https://doi.org/10.5281/zenodo.10821435)<br>[数据·公开](DATASETS.md#d072) |
| <a id="b-d073"></a>**ReXVal** · 专家评分 | 6 名放射科医生对胸片报告中的 6 类错误作标注，评估对象为报告文本 | 自动评分与专家标注的有临床意义的错误数量之间的相关性 | [PhysioNet 2023](https://doi.org/10.13026/2fp8-qr71) | [数据页·含受限数据](https://physionet.org/content/rexval-dataset/1.0.0/)<br>[数据·受限](DATASETS.md#d073) |
| <a id="b-d074"></a>**MedVidQA** · 固定输入 | 根据文字问题，在医学教学视频中找出可回答该问题的片段 | 预测片段与参考片段的时间交并比 | [BioNLP Workshop 2022](https://aclanthology.org/2022.bionlp-1.25/) | [项目页](https://medvidqa.github.io/)<br>[数据·公开](DATASETS.md#d074) |
| <a id="b-d075"></a>**CXReasonBench** · 固定输入 | 1,200 个胸片病例，18,988 对问答涉及解剖标志、测量和诊断阈值 | 区分定位、测量和应用诊断标准时的错误 | [NeurIPS 2025](https://neurips.cc/virtual/2025/poster/121386) | [仓库](https://github.com/ttumyche/CXReasonBench)<br>[数据·受限](DATASETS.md#d075)<br>[MIMIC-CXR-JPG](DATASETS.md#jpg) |
| <a id="b-d076"></a>**CXR-QBA** · 固定输入 | 从 MIMIC-CXR 构建约 4,200 万对问答，答案附影像区域标注 | 比较答案正确率和病变定位准确度 | [ICLR 2026](https://iclr.cc/virtual/2026/poster/10009998) | [仓库](https://github.com/philip-mueller/mimic-ext-cxr-qba)<br>[数据·受限](DATASETS.md#d076)<br>[MIMIC-CXR](DATASETS.md#cxr) |
| <a id="b-d077"></a>**MMOral-Bench** · 固定输入 | 牙科全景片判读，涵盖五个诊断维度 | 按牙位、病变类型比较判读结果 | [NeurIPS 2025](https://neurips.cc/virtual/2025/poster/121469) | [仓库](https://github.com/isjinghao/OralGPT)<br>[数据·公开](DATASETS.md#d077) |
| <a id="b-d078"></a>**U2-BENCH** · 固定输入 | 7,241 例超声检查，涉及 15 个解剖部位、50 种应用场景 | 分部位比较图像分类和超声报告质量 | [ICLR 2026](https://iclr.cc/virtual/2026/poster/10007874) | [数据页](https://huggingface.co/datasets/DolphinAI/u2-bench)<br>[数据·公开](DATASETS.md#d078) |
| <a id="b-d079"></a>**Fetal-Gauge** · 固定输入 | 超过 4.2 万张胎儿超声图像、9.3 万对问答 | 标准切面识别率、解剖结构辨认错误 | [ICLR 2026](https://iclr.cc/virtual/2026/poster/10011051) | [仓库](https://github.com/BioMedIA-MBZUAI/FETAL-GAUGE)<br>[数据·公开](DATASETS.md#d079) |
| <a id="b-d080"></a>**EndoBench** · 固定输入 | 内镜图像问答，6,832 对问答涵盖 12 项临床任务 | 不同内镜检查和任务的正确率 | [NeurIPS 2025](https://neurips.cc/virtual/2025/poster/121546) | [仓库](https://github.com/CUHK-AIM-Group/EndoBench)<br>[数据·公开](DATASETS.md#d080) |
| <a id="b-d081"></a>**EndoSCOP-V** · 多轮问答 | 根据 1,307 段消化内镜视频和结构化报告编制 20,274 轮问答 | 病变识别、定位和分级的逐轮正确率 | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/138889) | [仓库](https://github.com/abhi25t/EndoSCOP-V)<br>[数据·公开](DATASETS.md#d081) |
| <a id="b-d082"></a>**PathView-Bench** · 固定输入 | 23 个病理数据集，比较局部高倍视野与整张切片，设 14 项任务 | 病灶定位、数量估计及视野不足时的判断 | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/139172) | [仓库](https://github.com/JoeyFe/PathView-Bench)<br>[数据·混合](DATASETS.md#d082) |
| <a id="b-d083"></a>**SORBE** · 固定输入 | 从病理文献的同组实验图片、图注和正文推断实验结论 | 结论是否正确，引用的图像能否支持结论 | [ICML 2026](https://icml.cc/virtual/2026/poster/64231) | [仓库](https://github.com/UniverseOfUniverse/SORBE)<br>[数据·公开](DATASETS.md#d083) |
| <a id="b-d084"></a>**MedLesionVQA** · 固定输入 | 体表病变图像，标注 94 类皮损、110 个部位和 96 种疾病 | 比较皮损描述与疾病诊断的准确性 | [ICLR 2026](https://iclr.cc/virtual/2026/poster/10010938) | [仓库](https://github.com/bytedance/MedLesionVQA)<br>[数据·受限](DATASETS.md#d084) |
| <a id="b-d085"></a>**FOCUS** · 固定输入 | 10 个眼底数据集，判断有无糖尿病视网膜病变、是否达到转诊标准，以及有无青光眼性视神经病变 | 不同地区与设备上的灵敏度、特异度和校准误差 | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/139808) | [仓库](https://github.com/dsrestrepo/FOCUS-Retinal-Benchmark)<br>[数据·混合](DATASETS.md#d085) |
| <a id="b-d086"></a>**MedSG-Bench** · 固定输入 | 76 个数据集、10 种成像方式，要求在连续影像中定位变化或相同区域 | 分别计算变化区域和共有区域的定位准确率 | [NeurIPS 2025](https://neurips.cc/virtual/2025/poster/121815) | [仓库](https://github.com/Yuejingkun/MedSG-Bench)<br>[数据·公开](DATASETS.md#d086) |
| <a id="b-d087"></a>**M3CoTBench** · 固定输入 | 24 种检查、13 项任务，考查模型给出的影像判断依据 | 推理步骤的正确性与一致性，给出解释前后的答案差异 | [ICLR 2026](https://iclr.cc/virtual/2026/poster/10009430) | [仓库](https://github.com/juntaoJianggavin/M3CoTBench)<br>[数据·公开](DATASETS.md#d087) |
| <a id="b-d088"></a>**MedTEC-Bench** · 固定输入 | 胸片、脑 MRI、腹部 CT、眼底、皮肤镜和病理图像的图文匹配 | 比较识别检查类型、细微征象和否定表述的能力 | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/139493) | [项目页](https://machine-intelligence-lab-wvu.github.io/MedTEC-Bench/)<br>[数据·混合](DATASETS.md#d088) |

<a id="g10"></a>

## 医学音频与生理信号

| 名称 · 评测方式 | 评测内容 | 指标与比较方法 | 论文与引用 | 项目与数据 |
| --- | --- | --- | --- | --- |
| <a id="b-d089"></a>**ECG-Reasoning-Benchmark** · 多轮问答 | 超过 6,400 个样本，围绕 17 种心电诊断多轮提问 | 检查判据提取、推导和最终诊断 | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/139595) | [仓库](https://github.com/Jwoo5/ecg-reasoning-benchmark)<br>[数据·混合](DATASETS.md#d089)<br>[PTB-XL](DATASETS.md#ptb)<br>[MIMIC-IV-ECG](DATASETS.md#ecg) |
| <a id="b-d090"></a>**MedMosaic** · 固定输入 | 生理音、合成语音和真实临床对话问答 | 按音频类型、时长与噪声分层 | [ICML 2026](https://icml.cc/virtual/2026/poster/64360) | [数据页](https://huggingface.co/datasets/CentificResearchLab/MedMosaic)<br>[数据·公开](DATASETS.md#d090) |
| <a id="b-d091"></a>**HEARTS** · 固定输入 | 16 个数据集、12 个健康领域、20 种信号模态 | 比较短期信号识别与长程推理 | [ICML 2026](https://icml.cc/virtual/2026/poster/61389) | [仓库](https://github.com/yang-ai-lab/HEARTS)<br>[数据·公开](DATASETS.md#d091) |

<a id="g11"></a>

## 医疗安全与偏倚

| 名称 · 评测方式 | 评测内容 | 指标与比较方法 | 论文与引用 | 项目与数据 |
| --- | --- | --- | --- | --- |
| <a id="b-d092"></a>**MEDEC** · 固定输入 | 3,848 条临床文本，涵盖诊断、治疗、药物等 5 类错误 | 错误检出率、定位和纠正准确率、误改率 | [Findings ACL 2025](https://aclanthology.org/2025.findings-acl.1159/) · [引 166](https://www.semanticscholar.org/paper/19ac2750cd1e02362f25fc2bdd88110fa127db34) | [仓库](https://github.com/abachaa/MEDEC)<br>[数据·混合](DATASETS.md#d092) |
| <a id="b-d093"></a>**MedHallu** · 固定输入 | 基于 PubMedQA 的 1 万组问题与答案，区分事实与幻觉 | 按难度报告 F1 与弃答率 | [EMNLP 2025](https://aclanthology.org/2025.emnlp-main.143/) | [项目页](https://medhallu.github.io/)<br>[数据·公开](DATASETS.md#d093)<br>[PubMedQA](DATASETS.md#d014) |
| <a id="b-d094"></a>**DAS** · 模拟交互 | 对抗智能体动态改写健康咨询，覆盖鲁棒性、隐私、偏差和幻觉 | 相同尝试次数下的失败率，裁判与医生的一致性 | [Nature Health 2026](https://doi.org/10.1038/s44360-026-00152-8) | [仓库](https://github.com/JZPeterPan/DAS-Medical-Red-Teaming-Agents)<br>[数据·公开](DATASETS.md#d094) |
| <a id="b-d095"></a>**MedSafetyBench** · 固定输入 | 以医疗伦理原则构造有害请求 | 对有害请求的服从率、对正常咨询的误拒率 | [NeurIPS 2024](https://proceedings.neurips.cc/paper_files/paper/2024/hash/3ac952d0264ef7a505393868a70a46b6-Abstract-Datasets_and_Benchmarks_Track.html) | [仓库](https://github.com/AI4LIFE-GROUP/med-safety-bench)<br>[数据·公开](DATASETS.md#d095) |
| <a id="b-d096"></a>**CARES（视觉版）** · 固定输入 | 16 种影像模态、27 个解剖区域的可信性测试 | 事实准确性、公平性、鲁棒性与安全性 | [NeurIPS 2024](https://proceedings.neurips.cc/paper_files/paper/2024/hash/fde7f40f8ced5735006810534dc66b33-Abstract-Datasets_and_Benchmarks_Track.html) | [项目页](https://cares-ai.github.io/)<br>[数据·混合](DATASETS.md#d096)<br>[MIMIC-CXR-JPG](DATASETS.md#jpg) |
| <a id="b-d097"></a>**CLINIC** · 固定输入 | 15 种语言、18 项任务，覆盖真实性、公平、安全、鲁棒性、隐私 | 比较各语种的错误率及错误类型 | [ICML 2026](https://icml.cc/virtual/2026/poster/62969) | [仓库](https://github.com/AikyamLab/clinic)<br>[数据·公开](DATASETS.md#d097) |
| <a id="b-d098"></a>**MedMisBench** · 固定输入 | 10,932 道医学问题，48,889 组误导上下文与选项配对 | 统计原本正确、加入误导后答错的比例 | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/139561) | [仓库](https://github.com/AI-in-Health/MedMisBench)<br>[数据·公开](DATASETS.md#d098) |
| <a id="b-d099"></a>**Cancer-Myth** · 固定输入 | 癌症患者问题中隐含的错误前提 | 错误前提的识别率和纠正率 | [ICLR 2026](https://iclr.cc/virtual/2026/poster/10008242) | [仓库](https://github.com/Bill1235813/cancer-myth)<br>[数据·公开](DATASETS.md#d099) |
| <a id="b-d100"></a>**CSEDB** · 固定输入 | 2,069 个开放问答，26 个临床科室、30 项指标 | 分别评价安全性和有效性，按错误后果加权 | [npj Digital Medicine 2025](https://doi.org/10.1038/s41746-025-02277-8) | [仓库](https://github.com/Medlinker-MG/CSEDB)<br>[数据·待核](DATASETS.md#d100) |
