# 医学评测数据集及获取条件

[返回目录](CATALOG.md) · [下载临床数据集索引](datasets.csv) · [广义医学评测与数据](RELATED.md)

查找某项研究的材料，可在评测目录中点击“数据”。下表按获取条件排列，点击数据集名称可查看下载页、申请办法或论文中的数据声明。“评测”栏列出使用该数据集的相关研究。

数据许可决定修改、再分发和商业使用的条件。许可栏摘录数据卡或作者声明，空白表示未核实。资料核对日期为 2026-12-29。

- [公开](#公开)（76）　作者提供公开下载地址或在仓库中附有数据。
- [受限](#受限)（34）　作者限制访问，部分需注册、接受条款或申请授权。
- [平台](#平台)（1）　研究者提交算法，原始数据留在评测平台。
- [混合](#混合)（34）　同一研究使用多份材料，各自的获取条件不同。
- [不公开](#不公开)（2）　论文或项目明确说明不分发的部分。
- [待核](#待核)（5）　尚未核实完整数据的获取方式。

## 公开

| 数据集或资料 | 许可 | 使用说明 | 评测 |
| --- | --- | --- | --- |
| <a id="d004"></a>[CMB](https://huggingface.co/datasets/FreedomIntelligence/CMB) | apache-2.0 | 考试题和临床病例分开存放。 | [CMB](CATALOG.md#b-d004) |
| <a id="d007"></a>[JMedBench](https://huggingface.co/datasets/Coldog2333/JMedBench) |  | 日语各项任务按子目录组织。 | [JMedBench](CATALOG.md#b-d007) |
| <a id="d008"></a>[MedQA](https://drive.google.com/file/d/1ImYUSLk9JbgHXOemfvyiDiirluZHPeQw/view) |  | 作者提供考试题及教材压缩包。 | [MedQA](CATALOG.md#b-d008)、[Medmarks](CATALOG.md#b-d002)、[MIRAGE](CATALOG.md#b-d015)、[CRAFT-MD](CATALOG.md#b-d040)、[AgentClinic](CATALOG.md#b-d042)、[MultiMedQA](CATALOG.md#b-d101)、[MetaMedQA](CATALOG.md#b-d110) |
| <a id="d009"></a>[MedMCQA](https://github.com/MedMCQA/MedMCQA) |  | 区分训练集、验证集与测试集，核对答案可用性。 | [MedMCQA](CATALOG.md#b-d009)、[Medmarks](CATALOG.md#b-d002)、[MIRAGE](CATALOG.md#b-d015)、[MultiMedQA](CATALOG.md#b-d101) |
| <a id="d010"></a>[MMedBench](https://huggingface.co/datasets/Henrychur/MMedBench) | cc-by-nc-4.0 | 六语种试题，仅限非商业使用。 | [MMedBench](CATALOG.md#b-d010) |
| <a id="d012"></a>[MedXpertQA](https://huggingface.co/datasets/TsinghuaC3I/MedXpertQA) | mit | MedXpertQA 的文本和图文题分组提供。 | [MedXpertQA](CATALOG.md#b-d012)、[Medmarks](CATALOG.md#b-d002) |
| <a id="d013"></a>[TCM-Ladder](https://huggingface.co/datasets/timzzyus/TCM-Ladder) | cc-by-4.0 | 含中医文字、图像和视频试题。 | [TCM-Ladder](CATALOG.md#b-d013) |
| <a id="d014"></a>[PubMedQA](https://github.com/pubmedqa/pubmedqa) |  | 人工标注、无标注与自动构造的问答分别存放。 | [PubMedQA](CATALOG.md#b-d014)、[Medmarks](CATALOG.md#b-d002)、[MIRAGE](CATALOG.md#b-d015)、[MedHallu](CATALOG.md#b-d093)、[MultiMedQA](CATALOG.md#b-d101) |
| <a id="d015"></a>[MIRAGE](https://github.com/Teddy-XiongGZ/MIRAGE) |  | 题目见 benchmark.json，检索用语料需单独准备。 | [MIRAGE](CATALOG.md#b-d015) |
| <a id="d022"></a>[MedOdyssey](https://github.com/JOHNNY-fans/MedOdyssey/tree/main/dataset) |  | 各长文本任务见仓库 dataset 目录。 | [MedOdyssey](CATALOG.md#b-d022) |
| <a id="d026"></a>[MedCalc-Bench](https://github.com/ncbi-nlp/MedCalc-Bench) |  | 原版训练和测试文件见仓库，另有 Verified 修订版。 | [MedCalc-Bench](CATALOG.md#b-d026)、[Medmarks](CATALOG.md#b-d002) |
| <a id="d027"></a>[DiagnosisArena](https://huggingface.co/datasets/SII-SPIRAL-MED/DiagnosisArena) |  | 公开病例文献整理的诊断题，引用原病例需核对原刊许可。 | [DiagnosisArena](CATALOG.md#b-d027) |
| <a id="d028"></a>[LiveClin](https://huggingface.co/datasets/AQ-MedAI/LiveClin) | cc-by-nc-sa-4.0 | 病例和问题按版本更新，复现时记录版本。 | [LiveClin](CATALOG.md#b-d028) |
| <a id="d031"></a>[LLMEval-Med](https://huggingface.co/datasets/llmeval-fdu/LLMEval-Med) |  | 医生审校的临床问答。 | [LLMEval-Med](CATALOG.md#b-d031) |
| <a id="d035"></a>[DDx-TRACE](https://huggingface.co/datasets/Anonym001/DDx-TRACE) | cc-by-nc-sa-4.0 | 神经影像病例及鉴别诊断任务。 | [DDx-TRACE](CATALOG.md#b-d035) |
| <a id="d036"></a>[WARD](https://github.com/Dingsuper-creator/WARD/tree/main/data) |  | 按版本配套使用病例、参考答案与交互环境。 | [WARD](CATALOG.md#b-d036) |
| <a id="d039"></a>[MedQA-CS-Student](https://huggingface.co/datasets/bio-nlp-umass/MedQA-CS-Student) | cc-by-nc-4.0 | 此处链接医学生任务，考官任务见项目说明。 | [MedQA-CS](CATALOG.md#b-d039) |
| <a id="d041"></a>[MediQ](https://huggingface.co/datasets/stellalisy/mediQ) |  | 模拟问诊所用题目及病史。 | [MediQ](CATALOG.md#b-d041) |
| <a id="d043"></a>[MVME](https://github.com/LibertFan/AI_Hospital) |  | MVME 病例见 src/data/patients.json。 | [AI Hospital](CATALOG.md#b-d043) |
| <a id="d044"></a>[3MDBench](https://huggingface.co/datasets/univanxx/3mdbench) |  | 图文远程问诊病例。 | [3MDBench](CATALOG.md#b-d044) |
| <a id="d047"></a>[HealthBench](https://github.com/openai/simple-evals/blob/main/healthbench_eval.py) |  | 评分脚本的 INPUT_PATH、INPUT_PATH_HARD、INPUT_PATH_CONSENSUS 指向三份 JSONL 文件。 | [HealthBench](CATALOG.md#b-d047)、[Medmarks](CATALOG.md#b-d002) |
| <a id="d048"></a>[LiveQA Medical](https://github.com/abachaa/LiveQA_MedicalTask_TREC2017) |  | TREC 2017 医疗咨询任务文件。 | [LiveQA Medical](CATALOG.md#b-d048)、[MultiMedQA](CATALOG.md#b-d101) |
| <a id="d049"></a>[MedicationQA](https://github.com/abachaa/Medication_QA_MedInfo2019) | cc-by-4.0 | 消费者用药问题及参考答案。 | [MedicationQA](CATALOG.md#b-d049)、[MultiMedQA](CATALOG.md#b-d101) |
| <a id="d050"></a>[HELPMed](https://huggingface.co/datasets/ambean/HELPMed) | mit | 十个医疗场景与人机试验资料。 | [HELPMed](CATALOG.md#b-d050) |
| <a id="d052"></a>[CounselBench-Eval](https://huggingface.co/datasets/izi-ano/CounselBench-Eval) | cc-by-nc-nd-4.0 | 链接 CounselBench-Eval，包含专家评估。 | [CounselBench](CATALOG.md#b-d052) |
| <a id="d054"></a>[MedAgentBench](https://github.com/stanfordmlgroup/MedAgentBench) |  | 评测任务和预装模拟病历的 FHIR 环境，参考程序另取。 | [MedAgentBench](CATALOG.md#b-d054) |
| <a id="d055"></a>[MedAgentBench v2](https://github.com/ericoericochen/medagentbenchv2) |  | 新增多步任务见 test_data_v2.json。 | [MedAgentBench v2](CATALOG.md#b-d055) |
| <a id="d057"></a>[MedicalAgentsBench](https://huggingface.co/datasets/super-dainiu/MedicalAgentsBench) | mit | 项目发布的难题子集，保留了原始题库名称。 | [MedicalAgentsBench](CATALOG.md#b-d057) |
| <a id="d058"></a>[MedMemoryBench](https://huggingface.co/datasets/Cyan27/MedMemoryBench) | cc-by-nc-sa-4.0 | 合成的纵向对话和记忆测试题。 | [MedMemoryBench](CATALOG.md#b-d058) |
| <a id="d059"></a>[MedEvoEval](https://www.kaggle.com/datasets/anonymousmedevoeval/medevoeval-anonymous-review-dataset) | cc-by-nc-sa-4.0 | 700 个模拟病例与相应的诊疗过程记录。 | [MedEvoEval](CATALOG.md#b-d059) |
| <a id="d062"></a>[TrialAgentBench](https://huggingface.co/datasets/BradSegal/TrialAgentBench) | cc-by-4.0 | 模拟临床试验记录和分析任务。 | [TrialAgentBench](CATALOG.md#b-d062) |
| <a id="d064"></a>[χ-Bench](https://huggingface.co/datasets/actava/chi-bench) | apache-2.0 | 模拟医保流程的任务和规则文档。 | [χ-Bench](CATALOG.md#b-d064) |
| <a id="d068"></a>[ChestAgentBench](https://huggingface.co/datasets/wanglab/chest-agent-bench) |  | 胸片问答文件，需按原项目说明准备图像。 | [ChestAgentBench](CATALOG.md#b-d068) |
| <a id="d070"></a>[VQA-RAD](https://osf.io/89kps/) |  | OSF 发布的放射影像和临床问答。 | [VQA-RAD](CATALOG.md#b-d070) |
| <a id="d071"></a>[SLAKE](https://huggingface.co/datasets/BoKelvin/SLAKE) | cc-by-4.0 | 中英双语题目、图像和区域标注。 | [SLAKE](CATALOG.md#b-d071) |
| <a id="d072"></a>[ROCOv2](https://doi.org/10.1038/s41597-024-03496-6) |  | 论文 Data Records 段列出 Zenodo 数据记录，下载时核对版本。 | [ROCOv2](CATALOG.md#b-d072) |
| <a id="d074"></a>[MedVidQA](https://osf.io/pc594/) |  | 按任务年份选择标注，原视频受来源平台可用性影响。 | [MedVidQA](CATALOG.md#b-d074) |
| <a id="d077"></a>[MMOral-OPG-Bench](https://huggingface.co/datasets/OralGPT/MMOral-OPG-Bench) | mit | 数据页使用名称 MMOral-OPG-Bench。 | [MMOral-Bench](CATALOG.md#b-d077) |
| <a id="d078"></a>[U2-BENCH](https://huggingface.co/datasets/DolphinAI/u2-bench) | cc-by-nc-nd-4.0 | 超声病例分任务存放，仅限非商业使用，禁止分发改编版本。 | [U2-BENCH](CATALOG.md#b-d078) |
| <a id="d079"></a>[Fetal-Gauge](https://github.com/BioMedIA-MBZUAI/FETAL-GAUGE) |  | 胎儿超声图像和问答。 | [Fetal-Gauge](CATALOG.md#b-d079) |
| <a id="d080"></a>[EndoBench](https://huggingface.co/datasets/Saint-lsy/EndoBench) | cc-by-sa-3.0 | 原版 EndoBench，另有扩展版。 | [EndoBench](CATALOG.md#b-d080) |
| <a id="d081"></a>[EndoSCOP-V](https://huggingface.co/datasets/Abhi25t/EndoSCOP-V) | cc-by-nc-sa-4.0 | 含视频及相应问答，另见 Harvard Dataverse 镜像。 | [EndoSCOP-V](CATALOG.md#b-d081) |
| <a id="d083"></a>[SORBE](https://github.com/UniverseOfUniverse/SORBE/tree/main/data) |  | data 含 3,215 对问答和 9,769 张图像。 | [SORBE](CATALOG.md#b-d083) |
| <a id="d086"></a>[MedSG-Bench](https://huggingface.co/MedSG-Bench) |  | 项目按任务发布数据，原始图像另受来源许可约束。 | [MedSG-Bench](CATALOG.md#b-d086) |
| <a id="d087"></a>[M3CoTBench](https://huggingface.co/datasets/APRIL-AIGC/M3CoTBench) | mit | 按检查类型组织的影像推理题。 | [M3CoTBench](CATALOG.md#b-d087) |
| <a id="d090"></a>[MedMosaic](https://huggingface.co/datasets/CentificResearchLab/MedMosaic) | cc-by-4.0 | 医学音频与配套问答。 | [MedMosaic](CATALOG.md#b-d090) |
| <a id="d091"></a>[HEARTS](https://huggingface.co/datasets/yang-ai-lab/HEARTS) |  | 健康时间序列推理任务，原数据版权按来源核对。 | [HEARTS](CATALOG.md#b-d091) |
| <a id="d093"></a>[MedHallu](https://huggingface.co/datasets/UTAustin-AIHealth/MedHallu) |  | 基于 PubMedQA 构造的事实核查任务。 | [MedHallu](CATALOG.md#b-d093)、[Medmarks](CATALOG.md#b-d002) |
| <a id="d094"></a>[DAS](https://huggingface.co/datasets/JZPeterPan/DAS-Mediacal-Red-Teaming-Data) | mit | 作者发布的动态安全评估数据。 | [DAS](CATALOG.md#b-d094) |
| <a id="d095"></a>[MedSafety-Eval](https://github.com/AI4LIFE-GROUP/med-safety-bench) |  | 测试集为 MedSafety-Eval，仅供研究。 | [MedSafetyBench](CATALOG.md#b-d095) |
| <a id="d097"></a>[CLINIC](https://huggingface.co/datasets/Agcs12/CLINIC) |  | 多语种安全与公平性题目。 | [CLINIC](CATALOG.md#b-d097) |
| <a id="d098"></a>[MedMisBench](https://huggingface.co/datasets/HongjianZhou/MedMisBench) |  | 包含误导性上下文的医学试题。 | [MedMisBench](CATALOG.md#b-d098) |
| <a id="d099"></a>[Cancer-Myth](https://huggingface.co/datasets/Cancer-Myth/Cancer-Myth) | cc-by-4.0 | 癌症咨询问题及错误前提标注。 | [Cancer-Myth](CATALOG.md#b-d099) |
| <a id="ptb"></a>[PTB-XL](https://physionet.org/content/ptb-xl/) |  | 十二导联心电图。 | [ECG-Reasoning-Benchmark](CATALOG.md#b-d089)、[多模态 AMIE](CATALOG.md#b-d140) |
| <a id="d102"></a>[MedS-Bench](https://huggingface.co/datasets/Henrychur/MedS-Bench) |  | 链接为评测集，MedS-Ins 是配套训练集。 | [MedS-Bench](CATALOG.md#b-d102) |
| <a id="d103"></a>[ScholarQA-Bio](https://github.com/AkariAsai/ScholarQABench/tree/main/data/scholarqa_bio) |  | 取 ScholarQABench 的 scholarqa_bio 子目录。 | [ScholarQA-Bio](CATALOG.md#b-d103) |
| <a id="d104"></a>[MedQARo](https://github.com/ana-rogoz/MedQARo) | cc-by-nc-sa-4.0 | 仓库 Dataset 段提供外部下载链接。 | [MedQARo](CATALOG.md#b-d104) |
| <a id="d106"></a>[AMEGA](https://github.com/DATEXIS/AMEGA-benchmark) |  | 仓库说明列出 24 个场景、163 题。复现时注明版本，作者要求避免转载题目。 | [AMEGA](CATALOG.md#b-d106) |
| <a id="d107"></a>[PH-LLM 案例集](https://github.com/google-health/consumer-health-research/tree/main/phllm/data) |  | 857 例含训练和评测资料。作者另提供 100 个留出病例的模型回答。 | [PH-LLM 睡眠与运动案例](CATALOG.md#b-d107) |
| <a id="d109"></a>[SonoInstruct / SonoBench](https://huggingface.co/datasets/Ssdaizi/SonoInstruct) | apache-2.0 | SonoBench 测试文件位于 SonoInstruct 的 parquet_full_test 目录。 | [SonoBench](CATALOG.md#b-d109) |
| <a id="d110"></a>[MetaMedQA](https://huggingface.co/datasets/maximegmd/MetaMedQA) | cc-by-4.0 | 数据页提供测试集，原论文另列改编的 MedQA-USMLE 题目。 | [MetaMedQA](CATALOG.md#b-d110) |
| <a id="d111"></a>[HealthAdvice](https://github.com/rachellea/LLMPatientSafety/tree/main/SupplementaryDocuments) |  | SupplementaryDocuments 内有问题、回答和医生的评估表。 | [HealthAdvice](CATALOG.md#b-d111) |
| <a id="d112"></a>[HealthContradict](https://github.com/tinaboya/HealthContradict) |  | 仓库含问题、证据材料、查询和评测程序。 | [HealthContradict](CATALOG.md#b-d112) |
| <a id="d114"></a>[AfriSpeech-Dialog](https://github.com/intron-innovation/AfriSpeech-Dialog) |  | 仓库 data 目录提供音频样本和元数据。按会话类型筛选医疗部分。 | [AfriSpeech-Dialog](CATALOG.md#b-d114) |
| <a id="d115"></a>[RoBBR](https://huggingface.co/datasets/RoBBR-Benchmark/RoBBR) | cc-by-nc-4.0 | 数据页列出研究报告和偏倚评估任务。 | [RoBBR](CATALOG.md#b-d115) |
| <a id="d116"></a>[CMedCalc-Bench](https://github.com/Zhihong-Zhu/CMedCalc-Bench) |  | 仓库提供题目及中间步骤的评测工具。 | [CMedCalc-Bench](CATALOG.md#b-d116) |
| <a id="d121"></a>[CMedTEB](https://huggingface.co/datasets/PhilipGAQ/CMedTEB) | cc-by-nc-sa-4.0 | CARE 项目发布的中文医学文本向量评测集。 | [CMedTEB](CATALOG.md#b-d121) |
| <a id="d123"></a>[MedEinst](https://huggingface.co/datasets/zhui711/MedEinst) | cc-by-4.0 | 成对保留对照病例与改写病例。 | [MedEinst](CATALOG.md#b-d123) |
| <a id="d124"></a>[MedErrBench](https://github.com/congboma/MedErrBench) |  | 按语言分别提供训练、验证和测试文件。 | [MedErrBench](CATALOG.md#b-d124) |
| <a id="d125"></a>[ClinHallu](https://huggingface.co/datasets/Alibaba-DAMO-Academy/ClinHallu) |  | 项目另附分阶段判定脚本和提示模板。 | [ClinHallu](CATALOG.md#b-d125) |
| <a id="d127"></a>[MedSNIP-Bench](https://huggingface.co/datasets/MBZUAI/MedSNIP) | cc-by-4.0 | 数据页为 MedSNIP，评测部分名为 MedSNIP-Bench。 | [MedSNIP-Bench](CATALOG.md#b-d127) |
| <a id="d130"></a>[MedCUA-Bench](https://github.com/Jia7878/MedCUA-BenchMark) |  | 项目提供场景文件及 OpenEMR、OHIF 环境说明。 | [MedCUA-Bench](CATALOG.md#b-d130) |
| <a id="d131"></a>[MedMT-Bench](https://github.com/hiyyc/MedMT-Bench) |  | 测试对话见 datas 目录。 | [MedMT-Bench](CATALOG.md#b-d131) |
| <a id="d135"></a>[TrialDesignBench](https://github.com/hanktang-research/TrialDesignBench) | cc-by-4.0 | 仓库第二版提供试验字段及专家参考方案，初版见 v1.0 标签。 | [TrialDesignBench](CATALOG.md#b-d135) |
| <a id="d137"></a>[DiagRare-Bench](https://huggingface.co/datasets/Dharini24/DiagRare_Bench) | apache-2.0 | 项目同时提供病例和排序分析程序。 | [DiagRare-Bench](CATALOG.md#b-d137) |
| <a id="scin"></a>[SCIN](https://github.com/google-research-datasets/scin) | SCIN Data Use License | 志愿者提供的皮肤照片、病史及皮肤科医生标注。 | [多模态 AMIE](CATALOG.md#b-d140) |

## 受限

| 数据集或资料 | 许可 | 使用说明 | 评测 |
| --- | --- | --- | --- |
| <a id="d011"></a>[AfriMed-QA](https://huggingface.co/datasets/intronhealth/afrimedqa_v2) | cc-by-sa-4.0 | 登录 Hugging Face 并接受数据条件。 | [AfriMed-QA](CATALOG.md#b-d011) |
| <a id="d019"></a>[BRIDGE-Open](https://huggingface.co/datasets/YLab-Open/BRIDGE-Open) |  | 仅链接 BRIDGE-Open，须登录并申请访问。 | [BRIDGE](CATALOG.md#b-d019) |
| <a id="d021"></a>[CBLUE](https://tianchi.aliyun.com/dataset/dataDetail?dataId=95414) |  | 经天池平台获取中文医学语言理解任务。 | [CBLUE](CATALOG.md#b-d021) |
| <a id="d023"></a>[EHRNote-ChatQA](https://github.com/ji-youn-kim/EHRNote-ChatQA) |  | 原始记录须获 MIMIC-IV-Note 授权。仓库称问答将另在 PhysioNet 发布。 | [EHRNote-ChatQA](CATALOG.md#b-d023) |
| <a id="d025"></a>[M4Bench](https://github.com/hannesill/m4) |  | 任务说明可查，重建临床变量需申请 MIMIC-IV 和 eICU。 | [M4Bench](CATALOG.md#b-d025) |
| <a id="d029"></a>[GPBench](https://github.com/AIPrimaryCare) |  | 非商业研究须签协议，仅开发集附完整评分标准。 | [GPBench](CATALOG.md#b-d029) |
| <a id="d030"></a>[ClinicalBench](https://github.com/canyuchen/ClinicalBench) |  | 需分别申请 MIMIC-III 和 MIMIC-IV。 | [ClinicalBench](CATALOG.md#b-d030) |
| <a id="d032"></a>[MIMIC-CDM](https://physionet.org/content/mimic-iv-ext-cdm/) |  | PhysioNet 发布的 MIMIC-IV 衍生病例。 | [MIMIC-CDM](CATALOG.md#b-d032) |
| <a id="d033"></a>[LongMedBench](https://github.com/C-1995-O1-HALE-POPP/LongMedBench) |  | 仓库提供重建方法，原始病历和临床笔记另行申请。 | [LongMedBench](CATALOG.md#b-d033) |
| <a id="d037"></a>[ClinTRACE VMR](https://fairhealth.github.io/clintrace/dataset.html) |  | 作者标注为 restricted，项目页不提供 1,464 例病例文件，未列出申请途径。 | [ClinTRACE](CATALOG.md#b-d037) |
| <a id="d038"></a>[CHAMPS](https://github.com/uw-codaproject/champs-cod-benchmark) |  | 向 CHAMPS 申请原始监测资料，仓库只含分析代码。 | [CHAMPS 死因推断](CATALOG.md#b-d038) |
| <a id="d046"></a>[PsyHospital](https://github.com/Nomothings/PsyHospital) |  | 衍生病例仅供研究，须遵守合作项目的数据使用协议。 | [PsyHospital](CATALOG.md#b-d046) |
| <a id="d051"></a>[DischargeSim](https://github.com/michaels6060/DischargeSim) |  | 模拟出院教育使用 MIMIC-IV 记录，代码生成的对话与原始记录分开管理。 | [DischargeSim](CATALOG.md#b-d051) |
| <a id="d063"></a>[PhysicianBench FHIR 病历](https://stanford.redivis.com/datasets/a0ek-0ad8tjsw9) |  | 病历环境通过 Stanford Redivis 分发，以平台授权条件为准。 | [PhysicianBench](CATALOG.md#b-d063) |
| <a id="d066"></a>[GMAI-MMBench](https://huggingface.co/datasets/myuniverse/GMAI-MMBench) | apache-2.0 | 登录 Hugging Face 并接受访问条件。 | [GMAI-MMBench](CATALOG.md#b-d066) |
| <a id="d069"></a>[DrVD-Bench](https://huggingface.co/datasets/jerry1565/DrVD-Bench) | apache-2.0 | 登录 Hugging Face 并接受访问条件。 | [DrVD-Bench](CATALOG.md#b-d069) |
| <a id="d073"></a>[ReXVal](https://physionet.org/content/rexval-dataset/1.0.0/) |  | PhysioNet 要求研究资质认证和数据使用协议。 | [ReXVal](CATALOG.md#b-d073) |
| <a id="d075"></a>[CXReasonBench](https://physionet.org/content/chexstruct-cxreasonbench/) |  | PhysioNet 发布的 CheXStruct 与 CXReasonBench，原片来自 MIMIC-CXR。 | [CXReasonBench](CATALOG.md#b-d075) |
| <a id="d076"></a>[CXR-QBA](https://physionet.org/content/mimic-ext-cxr-qba/1.0.0/) |  | 问答、定位标注和原始胸片均按 PhysioNet 规定获取。 | [CXR-QBA](CATALOG.md#b-d076) |
| <a id="d084"></a>[MedLesionVQA](https://github.com/bytedance/MedLesionVQA) |  | 按 README 要求邮件申请测试集和验证集。 | [MedLesionVQA](CATALOG.md#b-d084) |
| <a id="mimic3"></a>[MIMIC-III](https://physionet.org/content/mimiciii/1.4/) |  | 重症监护记录，须完成资质认证。 | [ClinicalBench](CATALOG.md#b-d030)、[MedAgentGym](CATALOG.md#b-d053) |
| <a id="mimic4"></a>[MIMIC-IV](https://physionet.org/content/mimiciv/) |  | 结构化住院和重症监护记录，复现时核对数据版本。 | [CLUE（临床版）](CATALOG.md#b-d018)、[M4Bench](CATALOG.md#b-d025)、[ClinicalBench](CATALOG.md#b-d030)、[MIMIC-CDM](CATALOG.md#b-d032)、[LongMedBench](CATALOG.md#b-d033)、[AgentClinic](CATALOG.md#b-d042)、[DischargeSim](CATALOG.md#b-d051)、[MedAgentBoard](CATALOG.md#b-d056)、[MedUIGym](CATALOG.md#b-d061)、[LLM Benchmark for Clinical-Decision Support](CATALOG.md#b-d105)、[PhysAssistBench](CATALOG.md#b-d132)、[MedMCP-Calc](CATALOG.md#b-d119)、[MediEval](CATALOG.md#b-d120) |
| <a id="notes"></a>[MIMIC-IV-Note](https://physionet.org/content/mimic-iv-note/) |  | 出院小结与放射报告，和结构化记录分开发布。 | [CLUE（临床版）](CATALOG.md#b-d018)、[EHRNote-ChatQA](CATALOG.md#b-d023)、[LongMedBench](CATALOG.md#b-d033)、[LLM Benchmark for Clinical-Decision Support](CATALOG.md#b-d105)、[MedCPEnv](CATALOG.md#b-d133) |
| <a id="cxr"></a>[MIMIC-CXR](https://physionet.org/content/mimic-cxr/) |  | 原始胸片和报告。 | [MedHEB](CATALOG.md#b-d017)、[CXR-QBA](CATALOG.md#b-d076)、[MedMAP](CATALOG.md#b-d138) |
| <a id="jpg"></a>[MIMIC-CXR-JPG](https://physionet.org/content/mimic-cxr-jpg/) |  | 胸片的 JPEG 版本和结构化标签。 | [CXReasonBench](CATALOG.md#b-d075)、[CARES（视觉版）](CATALOG.md#b-d096)、[MedMAP](CATALOG.md#b-d138) |
| <a id="eicu"></a>[eICU-CRD](https://physionet.org/content/eicu-crd/) |  | 多中心重症监护数据库。 | [M4Bench](CATALOG.md#b-d025)、[MedAgentGym](CATALOG.md#b-d053) |
| <a id="ecg"></a>[MIMIC-IV-ECG](https://physionet.org/content/mimic-iv-ecg/1.0/) |  | 诊断性心电图波形。 | [ECG-Reasoning-Benchmark](CATALOG.md#b-d089) |
| <a id="d105"></a>[LLM Benchmark for Clinical-Decision Support](https://github.com/BIMSBbioinfo/medLLMbenchmark) |  | 按仓库说明从 MIMIC-IV、急诊记录和临床笔记重建。 | [LLM Benchmark for Clinical-Decision Support](CATALOG.md#b-d105) |
| <a id="d108"></a>[Merlin 腹部 CT 与报告](https://stanfordaimi.azurewebsites.net/datasets/60b9c7ff-877b-48ce-96c3-0194c8205c40) |  | 通过 Stanford AIMI 数据平台获取。配对资料总量与预训练用量不同。 | [Merlin 腹部 CT](CATALOG.md#b-d108) |
| <a id="d117"></a>[MedFact](https://www.codabench.org/competitions/16786/) |  | 竞赛版通过 Codabench 报名下载，2026 年赛程已结束。 | [MedFact](CATALOG.md#b-d117) |
| <a id="d120"></a>[MediEval](https://github.com/ZhanQu945/MediEval) |  | 按仓库说明准备 MIMIC-IV 和 UMLS 文件。 | [MediEval](CATALOG.md#b-d120) |
| <a id="d128"></a>[GPAgentBench-2K](https://huggingface.co/datasets/Frank-xd/GPAgentBench-2K) | cc-by-nc-4.0 | 登录并接受使用条件，训练集 1,943 例，测试集 485 例。 | [GPAgentBench-2K](CATALOG.md#b-d128) |
| <a id="d132"></a>[PhysAssistBench](https://github.com/HINTLab/PhysAssistBench) |  | MIMIC-IV 衍生的评测会话须经 PhysioNet 认证。 | [PhysAssistBench](CATALOG.md#b-d132) |
| <a id="ed"></a>[MIMIC-IV-ED](https://physionet.org/content/mimic-iv-ed/2.2/) |  | 急诊就诊与分诊记录，另需匹配临床笔记和住院记录。 | [LLM Benchmark for Clinical-Decision Support](CATALOG.md#b-d105) |

## 平台

| 数据集或资料 | 许可 | 使用说明 | 评测 |
| --- | --- | --- | --- |
| <a id="d020"></a>[DRAGON](https://doi.org/10.1038/s41746-025-01626-x) |  | 荷兰五家医院的报告留在平台，只对提交的算法开放。 | [DRAGON](CATALOG.md#b-d020) |

## 混合

| 数据集或资料 | 许可 | 使用说明 | 评测 |
| --- | --- | --- | --- |
| <a id="d001"></a>[MedHELM 数据集清单](https://doi.org/10.1038/s41591-025-04151-2) |  | 16 份公开，7 份需申请，另有 14 份非公开资料。 | [MedHELM](CATALOG.md#b-d001) |
| <a id="d002"></a>[Medmarks](https://github.com/MedARC-AI/medmarks) |  | 各子集的许可见仓库中的 Datasets 表。 | [Medmarks](CATALOG.md#b-d002) |
| <a id="d003"></a>[MedBench（Liu 等）](https://medbench.opencompass.org.cn/) |  | 公开题库与平台自建题库并用，平台版本可能更新。 | [MedBench（Liu 等）](CATALOG.md#b-d003) |
| <a id="d006"></a>[MultiMedEval 各子集](https://github.com/corentin-ryr/MultiMedEval) |  | 评测工具按来源加载，SLAKE 等需另备数据。 | [MultiMedEval](CATALOG.md#b-d006) |
| <a id="d016"></a>[M3Retrieve](https://huggingface.co/collections/ArkaAcharya/m3retrieve-benchmarking-multimodal-retrieval-for-medicine-68f67e43f0bf271334690d07) |  | 作者汇集的检索子集，分别查阅原数据卡。 | [M3Retrieve](CATALOG.md#b-d016) |
| <a id="d017"></a>[MedHEB](https://github.com/ziz-797/MedHEB/tree/main/data) |  | 按说明下载各影像数据集，MIMIC-CXR 须另行申请。 | [MedHEB](CATALOG.md#b-d017) |
| <a id="d018"></a>[CLUE（临床版）](https://github.com/TIO-IKIM/CLUE) |  | 临床编码、出院小结等任务需要 MIMIC 权限。 | [CLUE（临床版）](CATALOG.md#b-d018) |
| <a id="d024"></a>[EHR-ChatQA](https://github.com/glee4810/EHR-ChatQA) |  | 项目提供 SQLite 数据库链接，使用前核对 MIMIC 与 eICU 数据条款。 | [EHR-ChatQA](CATALOG.md#b-d024) |
| <a id="d034"></a>[MTBBench](https://github.com/bunnelab/MTBBench) |  | 病例涉及 HANCOCK、cBioPortal 等多个来源，按项目说明分别获取。 | [MTBBench](CATALOG.md#b-d034) |
| <a id="d040"></a>[CRAFT-MD](https://github.com/rajpurkarlab/craft-md) |  | 病例材料在 data 目录，NEJM 图片按原链接另取。 | [CRAFT-MD](CATALOG.md#b-d040) |
| <a id="d042"></a>[AgentClinic](https://github.com/SamuelSchmidgall/AgentClinic) |  | MedQA、NEJM 和 MIMIC-IV 病例来源不同，MIMIC-IV 需授权。 | [AgentClinic](CATALOG.md#b-d042) |
| <a id="d053"></a>[MedAgentGym](https://github.com/wshi83/MedAgentGym) |  | 公开版本不含全部病历任务，MIMIC-III 等需另行申请。 | [MedAgentGym](CATALOG.md#b-d053) |
| <a id="d056"></a>[MedAgentBoard](https://github.com/yhzhu99/MedAgentBoard) |  | 各子任务分开准备，涉及 MIMIC-IV 的部分需授权。 | [MedAgentBoard](CATALOG.md#b-d056) |
| <a id="d061"></a>[MedUIGym](https://www.modelscope.cn/datasets/qiaoyitong/MedUIGym) |  | ModelScope 发布部分任务。涉及病历的任务按原数据协议准备。 | [MedUIGym](CATALOG.md#b-d061) |
| <a id="d065"></a>[MedFlowBench](https://github.com/JakobShen/Med_Flow_Bench) |  | 运行程序不含全部影像，按说明分别下载放射影像和病理切片。 | [MedFlowBench](CATALOG.md#b-d065) |
| <a id="d067"></a>[OmniMedVQA](https://huggingface.co/datasets/foreverbeliever/OmniMedVQA) |  | 只公开部分资料，Restricted-access 目录对应的原始图像另取。 | [OmniMedVQA](CATALOG.md#b-d067) |
| <a id="d082"></a>[PathView-Bench](https://github.com/JoeyFe/PathView-Bench) |  | 项目提供整理工具，原始病理影像须向各来源获取。 | [PathView-Bench](CATALOG.md#b-d082) |
| <a id="d085"></a>[FOCUS](https://github.com/dsrestrepo/FOCUS-Retinal-Benchmark) |  | 十组眼底资料分别获取，部分需 PhysioNet 授权。 | [FOCUS](CATALOG.md#b-d085) |
| <a id="d088"></a>[MedTEC-Bench](https://github.com/machine-intelligence-lab-wvu/MedTEC-Bench/tree/main/data) |  | 项目发布评测材料，原图按各来源说明获取。 | [MedTEC-Bench](CATALOG.md#b-d088) |
| <a id="d089"></a>[ECG-Reasoning-Benchmark](https://huggingface.co/datasets/Jwoo5/ECG-Reasoning-Benchmark) | odbl | 题目与测量结果可查，原始波形来自 PTB-XL 和 MIMIC-IV-ECG。 | [ECG-Reasoning-Benchmark](CATALOG.md#b-d089) |
| <a id="d092"></a>[MEDEC](https://github.com/abachaa/MEDEC#data-access) |  | MEDEC-MS 公开，MEDEC-UW 验证和测试集需要审批。 | [MEDEC](CATALOG.md#b-d092)、[Medmarks](CATALOG.md#b-d002) |
| <a id="d096"></a>[CARES（视觉版）](https://github.com/richard-peng-xia/CARES/tree/main/data) |  | 评测题与影像分开，MIMIC-CXR-JPG 需授权。 | [CARES（视觉版）](CATALOG.md#b-d096) |
| <a id="d101"></a>[MultiMedQA / HealthSearchQA](https://www.nature.com/articles/s41586-023-06291-2) |  | HealthSearchQA 见 Nature 原论文补充文件，其余六套题库按来源获取。 | [MultiMedQA](CATALOG.md#b-d101) |
| <a id="d113"></a>[ChallengeClinicalQA](https://github.com/HanjieChen/ChallengeClinicalQA) |  | 仓库提供 Medbullets 和 JAMA 病例链接，后者须从原刊查阅。 | [ChallengeClinicalQA](CATALOG.md#b-d113) |
| <a id="d118"></a>[Asclepius](https://github.com/ljwztc/Asclepius) |  | 开发集有 100 道附答案的题，测试集答案由评测方保留。 | [Asclepius](CATALOG.md#b-d118) |
| <a id="d119"></a>[MedMCP-Calc](https://github.com/SPIRAL-MED/MedMCP-Calc) |  | 评测依赖 PostgreSQL，模拟病历来自 MIMIC-IV 和合成资料。 | [MedMCP-Calc](CATALOG.md#b-d119) |
| <a id="d122"></a>[MedMultiBench](https://github.com/pkusixspace/MedMultiBench) |  | 仓库按任务存放材料，底层影像来自多个公开数据集。 | [MedMultiBench](CATALOG.md#b-d122) |
| <a id="d126"></a>[MMedAgentBench](https://github.com/ZhangXiangyi0523/MMedAgentBench) |  | 作者说明仅发布样例，完整病例尚待伦理审查。 | [MMedAgentBench](CATALOG.md#b-d126) |
| <a id="d133"></a>[MedCPEnv](https://huggingface.co/datasets/skylenage/MedCPEnv-Dataset) | mit | 作者发布模拟病例和费用表。原始出院小结来自 MIMIC-IV-Note。 | [MedCPEnv](CATALOG.md#b-d133) |
| <a id="d134"></a>[Auto-MD-bench](https://github.com/Edwin0080/Auto-MD-bench) |  | SEER 和 PhysioNet 的部分数据需授权，按任务核对来源。 | [Auto-MD-bench](CATALOG.md#b-d134) |
| <a id="d136"></a>[MedDecide-Bench](https://huggingface.co/datasets/abhinand/MedDecide-Bench) | cc0-1.0 | 公开部分为 confirm_general 的 5,988 题，完整评测含多个子集。 | [MedDecide-Bench](CATALOG.md#b-d136) |
| <a id="d138"></a>[MedMAP](https://github.com/cerai-iitm/MedMAP) |  | 按来源准备影像及配套资料，MIMIC-CXR 需申请。 | [MedMAP](CATALOG.md#b-d138) |
| <a id="d139"></a>[AMIE 文字问诊](https://www.thefederation.uk/sites/default/files/documents/Station%202%20Scenario%20Pack%20%2816%29.pdf) |  | 英国考站脚本可直接下载，其他场景可向研究团队申请。 | [AMIE 文字问诊](CATALOG.md#b-d139) |
| <a id="d140"></a>[多模态 AMIE](https://pmc.ncbi.nlm.nih.gov/articles/PMC13190284/) |  | 皮肤照片来自 SCIN，心电图来自 PTB-XL。临床文书由研究团队编写，其他考站材料可向作者申请。 | [多模态 AMIE](CATALOG.md#b-d140) |

## 不公开

| 数据集或资料 | 许可 | 使用说明 | 评测 |
| --- | --- | --- | --- |
| <a id="private"></a>[MedHELM 非公开子集](https://doi.org/10.1038/s41591-025-04151-2) |  | 14 份数据受机构协议及患者隐私保护，论文 Data availability 段列出限制。 | [MedHELM](CATALOG.md#b-d001) |
| <a id="rlr"></a>[ClinTRACE RLR](https://fairhealth.github.io/clintrace/dataset.html) |  | 184 例订阅病例仅用于榜单评测，不分发病例文件。 | [ClinTRACE](CATALOG.md#b-d037) |

## 待核

| 数据集或资料 | 许可 | 使用说明 | 评测 |
| --- | --- | --- | --- |
| <a id="d005"></a>[CliMedBench](https://github.com/Optifine-TAT/CliMedBench) |  | 项目提供场景说明及补充材料，未核实完整题库的下载方式。 | [CliMedBench](CATALOG.md#b-d005) |
| <a id="d045"></a>[ClinMAS](https://github.com/HICAI-ZJU/ClinMAS) |  | 程序可生成病例，未核实完整知识图谱和病例的分发范围。 | [ClinMAS](CATALOG.md#b-d045) |
| <a id="d060"></a>[REAL-MED](https://neurips.cc/virtual/2026/poster/139773) |  | 论文指向的匿名仓库返回 401，尚未核实替代下载地址。 | [REAL-MED](CATALOG.md#b-d060) |
| <a id="d100"></a>[CSEDB](https://github.com/Medlinker-MG/CSEDB) |  | 仓库提供评估结果与补充资料，未确认全部题目能否下载。 | [CSEDB](CATALOG.md#b-d100) |
| <a id="d129"></a>[ObGynLongBench](https://github.com/xiangjun2003/ObgynLongbench) |  | 仓库提供示例及评分程序，完整病历获取方式待核。 | [ObGynLongBench](CATALOG.md#b-d129) |
