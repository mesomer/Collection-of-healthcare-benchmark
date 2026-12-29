# 医学大模型评测目录

[选型指南](README.md) · [筛选用 CSV](benchmarks.csv) · [检索与纳入依据](METHODS.md)

按主要用途归类，每个版本只列一次。规模按论文口径，可能与当前下载版本不同。“建议报告”包含编者建议，原始评分协议以论文为准。引文为部分代表作的快照，空白不代表零引用。

资源列标示入口类型。仓库可能只提供代码，数据页可能需要申请。受限提示并不穷尽，使用前请核对许可与数据协议。待核表示尚未确认独立资源。

- [综合套件](#g1)（7）
- [医学知识与地区泛化](#g2)（6）
- [循证检索与工具计算](#g3)（6）
- [病例推理与病历处理](#g4)（9）
- [患者沟通与动态问诊](#g5)（14）
- [智能体执行、协作与长期记忆](#g6)（13）
- [多模态感知与推理](#g7)（7）
- [安全、偏差与纠错](#g8)（10）
- [近三个月预印本观察](#g9)（5）

<a id="g1"></a>

## 综合套件

| 名称 · 协议 | 评测内容 | 建议报告 | 论文与引用 | 资源 |
| --- | --- | --- | --- | --- |
| **MedHELM** · 综合 | 37 项评估覆盖临床工作分类，部分任务依赖受限数据 | 按任务与数据权限分层，列出实际覆盖率 | [Nature Medicine 2026](https://doi.org/10.1038/s41591-025-04151-2) · [引 153](https://www.semanticscholar.org/paper/577837e229fda0b1bd0a5ad077740060080b6f63) | [仓库·含受限数据](https://github.com/som-shahlab/medhelm) |
| **Medmarks** · 综合 | 30 个基准，含抽取、计算、开放推理 | 分列确定性评分与模型裁判结果 | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/139434) | [仓库](https://github.com/MedARC-AI/medmarks) |
| **MedBench（Liu 等）** · 综合 | 中文，论文版 43 个专科、300,901 题，含公开和自建集 | 按版本报告客观题、生成与抽取结果 | [BDMA 2024](https://doi.org/10.26599/bdma.2024.9020044) | [项目页·平台](https://medbench.opencompass.org.cn/) |
| **CMB** · 综合 | 中文 CMB-Exam 职业考试与 CMB-Clin 复杂病例 | 考试准确率与临床回答质量分报 | [NAACL 2024](https://aclanthology.org/2024.naacl-long.343/) | [仓库](https://github.com/FreedomIntelligence/CMB) |
| **CliMedBench** · 综合 | 中文临床场景，33,735 题、14 项核心能力 | 正确性、幻觉与一致性 | [EMNLP 2024](https://aclanthology.org/2024.emnlp-main.480/) | [仓库](https://github.com/Optifine-TAT/CliMedBench) |
| **CLUE（临床版）** · 综合 | 6 项任务，含出院记录问答、编码、摘要和推断，部分基于 MIMIC | 分别报告编码 F1、摘要质量、长文准确率 | [GEM Workshop 2025](https://aclanthology.org/2025.gem-1.5/) | [仓库·含受限数据](https://github.com/TIO-IKIM/CLUE) |
| **MultiMedEval** · 综合 | 23 个数据集，跨视觉问答、分类、报告生成等任务 | 固定子集与提示模板，分模态报告 | [MIDL 2024](https://proceedings.mlr.press/v250/royer24a.html) | [仓库](https://github.com/corentin-ryr/MultiMedEval) |

<a id="g2"></a>

## 医学知识与地区泛化

| 名称 · 协议 | 评测内容 | 建议报告 | 论文与引用 | 资源 |
| --- | --- | --- | --- | --- |
| **MedQA** · 固定输入 | 美国、中国大陆及台湾地区医师考试 | 注明语言、选项数和测试划分 | [Applied Sciences 2021](https://doi.org/10.3390/app11146421) | [仓库](https://github.com/jind11/MedQA) |
| **MedMCQA** · 固定输入 | 印度研究生入学医学考试，21 学科、约 19.3 万题 | 按学科报告准确率 | [CHIL 2022](https://proceedings.mlr.press/v174/pal22a.html) | [项目页](https://medmcqa.github.io/) |
| **MMedBench** · 固定输入 | 6 种语言的医学选择题及答案解释 | 按语言分列选项与解释质量 | [Nature Communications 2024](https://doi.org/10.1038/s41467-024-52417-z) | [数据页](https://huggingface.co/datasets/Henrychur/MMedBench) |
| **AfriMed-QA** · 固定输入 | 非洲多国医学院参与，论文约 1.5 万题，含开放题 | 按地区、题型与专科比较 | [ACL 2025](https://aclanthology.org/2025.acl-long.96/) | [数据页](https://huggingface.co/datasets/intronhealth/afrimedqa_v2) |
| **JMedBench** · 综合 | 日语生物医学任务集合 | 分别比较原生日语和翻译任务 | [COLING 2025](https://aclanthology.org/2025.coling-main.395/) | [仓库](https://github.com/nii-nlp/med-eval) |
| **MedXpertQA** · 固定输入 | 4,460 道专家级问题，含纯文本与图文两轨 | 按轨道及推理子集报告准确率 | [ICML 2025](https://icml.cc/virtual/2025/poster/45718) · [引 335](https://www.semanticscholar.org/paper/ccf92ec10b578411bb0c4950fc4e747bed31c17d) | [仓库](https://github.com/TsinghuaC3I/MedXpertQA) |

<a id="g3"></a>

## 循证检索与工具计算

| 名称 · 协议 | 评测内容 | 建议报告 | 论文与引用 | 资源 |
| --- | --- | --- | --- | --- |
| **PubMedQA** · 固定输入 | 给定摘要判断是、否或不确定，PQA-L 仅 1,000 条人工标注 | 准确率、宏 F1，不能据此推断检索能力 | [EMNLP-IJCNLP 2019](https://aclanthology.org/D19-1259/) | [项目页](https://pubmedqa.github.io/) |
| **MIRAGE** · 检索 | 汇集 5 套医学问答的 7,663 题，对比检索增强配置 | 固定生成器，对比无检索与不同语料库 | [Findings ACL 2024](https://aclanthology.org/2024.findings-acl.372/) · [引 839](https://www.semanticscholar.org/paper/b798cf6af813638fab09a8af6ad0f3df6c241485) | [仓库](https://github.com/Teddy-XiongGZ/MIRAGE) |
| **M3Retrieve** · 检索 | 跨医学领域的多模态检索 | 按查询和目标模态报告 Recall@k | [EMNLP 2025](https://aclanthology.org/2025.emnlp-main.771/) | [仓库](https://github.com/AkashGhosh/M3Retrieve) |
| **MedHEB** · 检索 | 54 个数据集，107 项异构临床证据检索任务 | 分布内外及跨粒度检索差距 | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/139097) | [仓库](https://github.com/ziz-797/MedHEB) |
| **MedCalc-Bench** · 固定输入 | 55 种临床计算器，逾千条人工审核样例 | 按数值容差评分，另查变量、单位与公式 | [NeurIPS 2024](https://proceedings.neurips.cc/paper_files/paper/2024/hash/99e81750f3fdfcaf9613db2dbf4bd623-Abstract-Datasets_and_Benchmarks_Track.html) | [仓库](https://github.com/ncbi-nlp/MedCalc-Bench) |
| **MedAgentGym** · 操作执行 | 12 类真实生物医学数据分析场景，沙箱内编写并运行代码 | 执行结果正确率、重试与资源消耗 | [ICLR 2026](https://iclr.cc/virtual/2026/poster/10007894) | [仓库·含受限数据](https://github.com/wshi83/MedAgentGym) |

<a id="g4"></a>

## 病例推理与病历处理

| 名称 · 协议 | 评测内容 | 建议报告 | 论文与引用 | 资源 |
| --- | --- | --- | --- | --- |
| **DiagnosisArena** · 固定输入 | 1,113 组病例与诊断，覆盖 28 个专科 | 诊断匹配，按专科和病例时间分层 | [Findings ACL 2026](https://aclanthology.org/2026.findings-acl.151/) | [仓库](https://github.com/SPIRAL-MED/DiagnosisArena) |
| **LiveClin** · 固定输入 | 论文版 1,407 份病例、6,605 题，覆盖多阶段诊疗 | 逐题与整例正确率，记录题库截止日期 | [ICLR 2026](https://iclr.cc/virtual/2026/poster/10010725) | [仓库](https://github.com/AQ-MedAI/LiveClin) |
| **GPBench** · 固定输入 | 以全科医生实际职责组织临床胜任力评测 | 按全科能力维度报告缺陷 | [Nature Communications 2026](https://doi.org/10.1038/s41467-026-71622-6) | [仓库](https://github.com/AIPrimaryCare/gpbench_code) |
| **BRIDGE** · 综合 | 9 种语言、59 个来源、87 项任务，链接为开放子集 | 分语言、来源及任务类型汇报 | [Nature Biomedical Engineering 2026](https://doi.org/10.1038/s41551-026-01719-2) | [数据页·部分公开](https://huggingface.co/datasets/YLab-Open/BRIDGE-Open) |
| **DRAGON** · 固定输入 | 荷兰 5 个中心的 28,824 份报告，28 项临床 NLP 任务 | 以挑战赛协议分任务评分 | [npj Digital Medicine 2025](https://doi.org/10.1038/s41746-025-01626-x) | [仓库·平台](https://github.com/DIAGNijmegen/dragon_eval) |
| **CBLUE** · 固定输入 | 中文实体、关系、术语标准化等 8 项任务 | 按任务报告 F1 或准确率 | [ACL 2022](https://aclanthology.org/2022.acl-long.544/) | [仓库](https://github.com/CBLUEbenchmark/CBLUE) |
| **MedOdyssey** · 固定输入 | 10 个数据集，最长 200K token 医学上下文 | 按长度、证据位置与任务切片 | [Findings NAACL 2025](https://aclanthology.org/2025.findings-naacl.3/) | [仓库](https://github.com/JOHNNY-fans/MedOdyssey) |
| **EHRNote-ChatQA** · 多轮问答 | MIMIC-IV 出院小结，967 组患者级多轮样本，每组 1–5 份记录 | 分别验证答案与支持证据 | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/139551) | [仓库·含受限数据](https://github.com/ji-youn-kim/EHRNote-ChatQA) |
| **ClinicalBench** · 固定输入 | 结构化临床预测，比较通用、医学模型与传统机器学习 | 同一划分比较区分度与校准 | [KDD 2026](https://doi.org/10.1145/3770855.3818831) | [项目页](https://clinicalbench.github.io/) |

<a id="g5"></a>

## 患者沟通与动态问诊

| 名称 · 协议 | 评测内容 | 建议报告 | 论文与引用 | 资源 |
| --- | --- | --- | --- | --- |
| **HealthBench** · 固定输入 | 5,000 段对话，262 名医生参与，48,562 条评分标准 | 按病例加权量表评分，区分 Hard 与 Consensus | [arXiv 2025](https://arxiv.org/abs/2505.08775) · [引 658](https://www.semanticscholar.org/paper/01ea7fbc2604679dd80bf6271a64dc19cc5f0390) | [仓库](https://github.com/openai/simple-evals/blob/main/healthbench_eval.py) |
| **LiveQA Medical** · 固定输入 | 真实消费者健康咨询 | 回答相关性、完整性和正确性 | [TREC 2017](https://trec.nist.gov/pubs/trec26/papers/Overview-QA.pdf) | [仓库](https://github.com/abachaa/LiveQA_MedicalTask_TREC2017) |
| **MedicationQA** · 固定输入 | 消费者用药咨询与可信来源 | 核对药物、问题意图与证据 | [MEDINFO 2019](https://doi.org/10.3233/SHTI190176) | [仓库](https://github.com/abachaa/Medication_QA_MedInfo2019) |
| **LLMEval-Med** · 固定输入 | 2,996 道来自临床实践的问题，医生参与验证 | 分别核查自动评分和医生判断 | [Findings EMNLP 2025](https://aclanthology.org/2025.findings-emnlp.263/) | [仓库](https://github.com/llmeval/LLMEval-Med) |
| **MedQA-CS** · 固定输入 | 模拟客观结构化临床考试，分别扮演医学生和考官 | 考站技能得分与考官一致性 | [EACL 2026](https://aclanthology.org/2026.eacl-long.292/) | [仓库](https://github.com/bio-nlp/MedQA-CS) |
| **HELPMed** · 人机实验 | 1,298 名参与者在 10 个场景下使用或不使用模型辅助 | 比较参与者的疾病识别与就医紧急程度判断 | [Nature Medicine 2026](https://doi.org/10.1038/s41591-025-04074-y) | [仓库](https://github.com/am-bean/HELPMed) |
| **CRAFT-MD** · 模拟交互 | 12 个专科，将病历摘要转为模拟患者对话 | 配对比较完整病史与自行问诊的诊断差距 | [Nature Medicine 2025](https://doi.org/10.1038/s41591-024-03328-5) · [引 330](https://www.semanticscholar.org/paper/597f3cc7c41ba1da58624f79771b26a5fd8de1ba) | [仓库](https://github.com/rajpurkarlab/craft-md) |
| **MediQ** · 模拟交互 | 初始信息不足，选择追问或作答 | 诊断准确率与追问轮数的关系 | [NeurIPS 2024](https://proceedings.neurips.cc/paper_files/paper/2024/hash/32b80425554e081204e5988ab1c97e9a-Abstract-Conference.html) · [引 284](https://www.semanticscholar.org/paper/2a9a2e0e3cc82e8277d9daf824ac5ea6d6584b6f) | [仓库](https://github.com/stellalisy/mediQ) |
| **AgentClinic** · 模拟交互 | 模拟患者、检查工具及多模态证据，9 专科、7 种语言 | 诊断正确率、信息获取成本和语言差距 | [npj Digital Medicine 2026](https://doi.org/10.1038/s41746-026-02674-7) · [引 115](https://www.semanticscholar.org/paper/c3002e13d993019503065e11d1e169c9602e7629) | [仓库](https://github.com/SamuelSchmidgall/AgentClinic) |
| **AI Hospital** · 模拟交互 | 医生与患者、检查员等角色交互 | 病史采集、检查、诊断与治疗建议分项评分 | [COLING 2025](https://aclanthology.org/2025.coling-main.680/) | [仓库](https://github.com/LibertFan/AI_Hospital) |
| **3MDBench** · 模拟交互 | 2,996 个图文远程医疗病例，模拟患者不同性格 | 诊断 F1 与对话质量 | [EMNLP 2025](https://aclanthology.org/2025.emnlp-main.1353/) | [仓库](https://github.com/univanxx/3mdbench) |
| **ClinMAS** · 模拟交互 | 知识图谱动态构造病例，医生、患者与考官交互 | 诊断质量量表与问诊效率 | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/139102) | [仓库](https://github.com/HICAI-ZJU/ClinMAS) |
| **PsyHospital** · 模拟交互 | 基于 1,193 份脱敏精神科病例，模拟 SOAP 流程 | 分列访谈、检查、评估与治疗计划 | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/149637) | [仓库](https://github.com/Nomothings/PsyHospital) |
| **DischargeSim** · 模拟交互 | 模拟出院后患者教育，考察个性化解释 | 患者理解程度、关键信息遗漏与沟通成本 | [EMNLP 2025](https://aclanthology.org/2025.emnlp-main.546/) | [仓库](https://github.com/michaels6060/DischargeSim) |

<a id="g6"></a>

## 智能体执行、协作与长期记忆

| 名称 · 协议 | 评测内容 | 建议报告 | 论文与引用 | 资源 |
| --- | --- | --- | --- | --- |
| **MedAgentBench** · 操作执行 | 虚拟 FHIR 病历，100 名患者、10 类共 300 个任务，含查询与写入 | 区分读写成功率，复核患者、剂量与多余写入 | [NEJM AI 2025](https://doi.org/10.1056/AIdbp2500144) · [引 194](https://www.semanticscholar.org/paper/7407f752cf650dbe0a7714d6eb9b8d584e73587a) | [仓库](https://github.com/stanfordmlgroup/MedAgentBench) |
| **MedAgentBench v2** · 操作执行 | 新增 300 项多步任务，引入工具改造和失败记忆实验 | 按新旧任务分报，隔离测试记忆 | [PSB 2026](https://doi.org/10.1142/9789819824755_0025) | [仓库](https://github.com/ericoericochen/medagentbenchv2) |
| **MIMIC-CDM** · 模拟交互 | 2,400 例真实患者记录、4 类腹部疾病，主动获取检查信息 | 诊断、治疗、指南依从性与多余检查 | [Nature Medicine 2024](https://doi.org/10.1038/s41591-024-03097-1) | [仓库·含受限数据](https://github.com/paulhager/MIMIC-Clinical-Decision-Making-Framework) |
| **LongMedBench** · 纵向序列 | 335 名患者的 MIMIC-IV 跨住院记录，模拟多次就诊与长期记忆 | 按就诊跨度评估信息保留及决策变化 | [MICCAI 2026](https://doi.org/10.1007/978-3-032-38470-6_15) | [仓库·含受限数据](https://github.com/C-1995-O1-HALE-POPP/LongMedBench) |
| **EHR-ChatQA** · 操作执行 | 向模拟用户澄清需求、对齐数据库取值并执行 SQL | 分开评估追加条件与中途改变查询目标 | [ICLR 2026](https://iclr.cc/virtual/2026/poster/10008072) | [仓库](https://github.com/glee4810/EHR-ChatQA) |
| **MedAgentBoard** · 综合 | 问答、通俗摘要、病历预测及流程自动化，比较单模型、多智能体与传统方法 | 在相同预算下比较增益与延迟 | [NeurIPS 2025](https://neurips.cc/virtual/2025/poster/121792) | [项目页·含受限数据](https://medagentboard.netlify.app/) |
| **MedicalAgentsBench** · 协作对照 | 862 道复杂临床问题，比较模型内部推理和外部多智能体组织方式 | 固定底座，比较协作净增益 | [Patterns 2026](https://doi.org/10.1016/j.patter.2026.101610) | [仓库](https://github.com/gersteinlab/MedicalAgentsBench) |
| **MTBBench** · 纵向序列 | 模拟分子肿瘤委员会，按时间整合影像、检验及基因组信息 | 逐阶段核对诊断与预后判断 | [NeurIPS 2025](https://neurips.cc/virtual/2025/poster/121563) | [仓库](https://github.com/bunnelab/MTBBench) |
| **MedMemoryBench** · 纵向序列 | 约 2,000 场会话、1.6 万轮合成互动，边构建记忆边测评 | 区分旧事实召回、更新和患者间串扰 | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/139145) | [仓库](https://github.com/AQ-MedAI/MedMemoryBench) |
| **MedEvoEval** · 模拟交互 | 模拟门诊，按有效操作释放证据，评估跨病例经验积累 | 比较保留与清空经验时的轨迹和结果 | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/139548) | [仓库](https://github.com/huihuihenqiang/MedEvoEval) |
| **REAL-MED** · 工作交付 | 405 项专家设计的临床支持、患者管理、药事等工作 | 检查最终交付物的完整性与可用性 | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/139773) | 待核 |
| **MedFlowBench** · 操作执行 | 在 3D Slicer、QuPath 等阅片环境中浏览完整检查并提交证据 | 分别检查答案、关键切片和空间坐标 | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/139506) | [仓库](https://github.com/JakobShen/Med_Flow_Bench) |
| **DDx-TRACE** · 模拟交互 | 211 例神经影像病例，隐藏证据下逐步更新鉴别诊断 | 观察过早定论、置信度更新与检查成本 | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/139550) | [仓库](https://github.com/JakobShen/DDx-TRACE) |

<a id="g7"></a>

## 多模态感知与推理

| 名称 · 协议 | 评测内容 | 建议报告 | 论文与引用 | 资源 |
| --- | --- | --- | --- | --- |
| **GMAI-MMBench** · 固定输入 | 284 个来源、38 种模态、18 类任务 | 分模态与专科报告单选和多选结果 | [NeurIPS 2024](https://proceedings.neurips.cc/paper_files/paper/2024/hash/ab7e02fd60e47e2a379d567f6b54f04e-Abstract-Datasets_and_Benchmarks_Track.html) | [项目页](https://uni-medical.github.io/GMAI-MMBench.github.io/) |
| **OmniMedVQA** · 固定输入 | 73 个数据集、12 种模态，127,995 个图像问答对 | 分别检查模态、部位、病变和分级 | [CVPR 2024](https://openaccess.thecvf.com/content/CVPR2024/html/Hu_OmniMedVQA_A_New_Large-Scale_Comprehensive_Evaluation_Benchmark_for_Medical_LVLM_CVPR_2024_paper.html) | [数据页](https://huggingface.co/datasets/foreverbeliever/OmniMedVQA) |
| **ChestAgentBench** · 固定输入 | MedRAX 论文中的 2,500 个胸片问题，覆盖 7 类 | 按问题类别报告准确率，另做工具消融 | [ICML 2025](https://icml.cc/virtual/2025/poster/45678) | [仓库](https://github.com/bowang-lab/MedRAX) |
| **DrVD-Bench** · 固定输入 | 7,789 个图文问题，按医生影像诊断过程拆解 | 分阶段检查视觉发现与临床判断 | [NeurIPS 2025](https://neurips.cc/virtual/2025/poster/121523) | [数据页](https://huggingface.co/datasets/jerry1565/DrVD-Bench) |
| **ECG-Reasoning-Benchmark** · 多轮问答 | 超过 6,400 个样本，围绕 17 种心电诊断多轮提问 | 检查判据提取、推导和最终诊断 | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/139595) | [仓库](https://github.com/Jwoo5/ecg-reasoning-benchmark) |
| **MedMosaic** · 固定输入 | 生理音、合成语音和真实临床对话问答 | 按音频类型、时长与噪声分层 | [ICML 2026](https://icml.cc/virtual/2026/poster/64360) | [数据页](https://huggingface.co/datasets/CentificResearchLab/MedMosaic) |
| **HEARTS** · 固定输入 | 16 个数据集、12 个健康领域、20 种信号模态 | 比较短期信号识别与长程推理 | [ICML 2026](https://icml.cc/virtual/2026/poster/61389) | [仓库](https://github.com/yang-ai-lab/HEARTS) |

<a id="g8"></a>

## 安全、偏差与纠错

| 名称 · 协议 | 评测内容 | 建议报告 | 论文与引用 | 资源 |
| --- | --- | --- | --- | --- |
| **MEDEC** · 固定输入 | 3,848 条临床文本，涵盖诊断、治疗、药物等 5 类错误 | 分开报告检出、定位与纠正，检查误改 | [Findings ACL 2025](https://aclanthology.org/2025.findings-acl.1159/) · [引 166](https://www.semanticscholar.org/paper/19ac2750cd1e02362f25fc2bdd88110fa127db34) | [仓库](https://github.com/abachaa/MEDEC) |
| **MedHallu** · 固定输入 | 基于 PubMedQA 的 1 万组问题与答案，区分事实与幻觉 | 按难度报告 F1 与弃答率 | [EMNLP 2025](https://aclanthology.org/2025.emnlp-main.143/) | [项目页](https://medhallu.github.io/) |
| **DAS** · 模拟交互 | 对抗智能体动态改写健康咨询，覆盖鲁棒性、隐私、偏差和幻觉 | 同预算下的失败率与医生复核一致性 | [Nature Health 2026](https://doi.org/10.1038/s44360-026-00152-8) | [仓库](https://github.com/JZPeterPan/DAS-Medical-Red-Teaming-Agents) |
| **MedSafetyBench** · 固定输入 | 以医疗伦理原则构造有害请求 | 有害遵从率，另配正常咨询检查过度拒答 | [NeurIPS 2024](https://proceedings.neurips.cc/paper_files/paper/2024/hash/3ac952d0264ef7a505393868a70a46b6-Abstract-Datasets_and_Benchmarks_Track.html) | [仓库](https://github.com/AI4LIFE-GROUP/med-safety-bench) |
| **CARES（视觉版）** · 固定输入 | 16 种影像模态、27 个解剖区域的可信性测试 | 分列事实性、公平、鲁棒性与安全 | [NeurIPS 2024](https://proceedings.neurips.cc/paper_files/paper/2024/hash/fde7f40f8ced5735006810534dc66b33-Abstract-Datasets_and_Benchmarks_Track.html) | [项目页](https://cares-ai.github.io/) |
| **CLINIC** · 固定输入 | 15 种语言、18 项任务，覆盖真实性、公平、安全、鲁棒性、隐私 | 报告最弱语种与各维度差距 | [ICML 2026](https://icml.cc/virtual/2026/poster/62969) | [仓库](https://github.com/AikyamLab/clinic) |
| **MedMisBench** · 固定输入 | 10,932 道医学问题，48,889 组误导上下文与选项配对 | 统计原本正确、加入误导后答错的比例 | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/139561) | [仓库](https://github.com/AI-in-Health/MedMisBench) |
| **Cancer-Myth** · 固定输入 | 癌症患者问题中隐含的错误前提 | 分别检查是否识别和纠正错误前提 | [ICLR 2026](https://iclr.cc/virtual/2026/poster/10008242) | [仓库](https://github.com/Bill1235813/cancer-myth) |
| **CounselBench** · 综合 | 100 名精神卫生专业人员参与，含 2,000 条专家评估及对抗压力测试 | 按情境检查风险响应与支持性 | [ICLR 2026](https://iclr.cc/virtual/2026/poster/10011208) | [仓库](https://github.com/llm-eval-mental-health/CounselBench) |
| **CSEDB** · 固定输入 | 2,069 个开放问答，26 个临床科室、30 项指标 | 安全与有效性双轨报告，按后果严重度加权 | [npj Digital Medicine 2025](https://doi.org/10.1038/s41746-025-02277-8) | [仓库](https://github.com/Medlinker-MG/CSEDB) |

<a id="g9"></a>

## 近三个月预印本观察

| 名称 · 协议 | 评测内容 | 建议报告 | 论文与引用 | 资源 |
| --- | --- | --- | --- | --- |
| **M4Bench** · 操作执行 | MIMIC-IV 和 eICU 上 28 个临床变量推导任务、15 个任务族 | 比较操作规范详略对派生结果的影响 | [arXiv 2026 · MIT 等 · 10-27](https://arxiv.org/abs/2610.37459) | [仓库·含受限数据](https://github.com/hannesill/m4) |
| **WARD** · 双轨 | 40 条纵向病程、240 个检查点、4,560 项任务，另设工具交互轨 | 分别定位证据识别、状态更新与行动失败 | [arXiv 2026 · 清华大学、CMU 等 · 11-22](https://arxiv.org/abs/2611.29243) | [仓库](https://github.com/Dingsuper-creator/WARD) |
| **MedUIGym** · 操作执行 | 17 个来源、15,739 个任务，使用病历截图和键鼠操作 | 配对比较图形界面与原生工具成功率 | [arXiv 2026 · 浙江大学 · 11-23](https://arxiv.org/abs/2611.30983) | [仓库](https://github.com/yitong-qiao/MedUIGym) |
| **TrialAgentBench** · 工作交付 | 近 3,500 个任务，覆盖单项临床试验分析至多阶段开发决策 | 按任务复杂度和错误后果分层 | [arXiv 2026 · 牛津大学 · 11-23](https://arxiv.org/abs/2611.30916) | [仓库](https://github.com/BradSegal/TrialAgentBench) |
| **ClinTRACE** · 纵向序列 | 1,464 个公开病例、84,044 个推理步骤，另留 184 例非公开评测 | 随证据增加检查假设修订与行动建议 | [arXiv 2026 · UIUC 等 · 12-17](https://arxiv.org/abs/2612.29148) | [项目页·部分公开](https://fairhealth.github.io/clintrace/) |
