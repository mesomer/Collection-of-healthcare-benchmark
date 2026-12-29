# 广义医学评测与数据资源

[返回首页](README.md) · [临床大模型评测](CATALOG.md) · [下载 CSV](related.csv) · [检索记录](METHODS.md#biomed-search)

本表收录 26 个方向的 184 条记录，其中基准 57 项、竞赛 66 项、资料 46 项、研究 13 项、平台 2 项。

寻找可复现的任务，可先看**基准**和**竞赛**。**资料**提供标注、随访或实验测量值，**研究**报告同一条件下的比较结果，**平台**提供跨队列或跨机构的评价工具。表中列出的比较方法也包括可用这些资料开展的分析。

| 方向 | 条目 | 方向 | 条目 |
| --- | ---: | --- | ---: |
| [人类遗传与疾病风险](#genetics) | 5 | [单细胞与转录组数据分析](#single) | 8 |
| [空间组学与组织成像](#spatial) | 7 | [显微图像与数字病理](#micro) | 12 |
| [分子性质与药物设计](#drug) | 6 | [临床试验、疗效与药物安全](#causal) | 6 |
| [影像重建与器官分割](#imaging) | 6 | [放射诊断与乳腺筛查](#radiology) | 10 |
| [骨科影像与骨龄](#msk) | 5 | [眼科、皮肤科与口腔医学](#special) | 10 |
| [超声测量与产科影像](#ultrasound) | 4 | [放射治疗计划](#rt) | 4 |
| [手术视频、机器人与术后随访](#surgery) | 9 | [电子病历、重症监护与预后](#ehr) | 9 |
| [心电、心音与床旁监护](#signal) | 14 | [睡眠、神经系统与脑机接口](#neuro) | 12 |
| [心理健康与认知评估](#mental) | 5 | [康复、运动功能与跌倒](#rehab) | 8 |
| [日常活动、膳食与血糖](#activity) | 7 | [公共卫生与卫生服务需求](#public) | 6 |
| [环境暴露、饮水与食品卫生](#environment) | 5 | [系统综述与循证医学](#evidence) | 6 |
| [医学术语、编码与文本标注](#coding) | 7 | [多中心协作与医疗数据共享](#privacy) | 4 |
| [医疗器械设计与验证](#device) | 6 | [模拟电路与印制电路板设计](#circuit) | 3 |

<a id="genetics"></a>

## 人类遗传与疾病风险

遗传变异检测有参考基因组可供逐位点核对。评估多基因风险评分时，还要看预测结果能否推广到不同人群。

| 名称与出处 | 类型 | 评测任务与比较方法 | 资料与获取方式 |
| --- | --- | --- | --- |
| [Genome in a Bottle](https://www.nist.gov/programs-projects/genome-bottle) | 资料 | 以经过验证的人类变异为参照，按基因组区域统计漏检和误报。 | NIST 发布参考样本和高置信区间。[hap.py](https://github.com/Illumina/hap.py) 提供比较工具。 |
| [GIAB · CMRG](https://github.com/usnistgov/giab-cmrg-benchmarkset) | 基准 | 检查结构复杂的疾病相关基因中的变异，比较难测区域和常规区域的检出率。 | NIST 提供基准集构建记录。 |
| [HG002 双倍体基准 · Cell 2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC13456413/) | 基准 | 用端粒到端粒的双倍体参考序列，检查以往基准未覆盖的区域及性染色体。 | 论文列出覆盖范围及参考版本。 |
| [CAGI](https://genomeinterpretation.org/) | 竞赛 | 预测遗传变异与表型的关系，待组织者公布实验或临床结果后评分。 | 各届题目分别列出数据和使用条件。 |
| [PGS-hub · Nature Communications 2026](https://doi.org/10.1038/s41467-026-68599-7) | 基准 | 比较 13 种多基因评分方法在英国生物样本库 36 种性状上的表现，按祖源分组。 | [分析程序](https://github.com/xinyu-c9/PGS-hub_offline)公开，个体资料须向 UK Biobank 申请。 |

<a id="single"></a>

## 单细胞与转录组数据分析

整合来自不同实验室的数据时，既要消除批次差异，也要保留细胞类型之间的差异。

| 名称与出处 | 类型 | 评测任务与比较方法 | 资料与获取方式 |
| --- | --- | --- | --- |
| [Open Problems · Nature Biotechnology 2025](https://doi.org/10.1038/s41587-025-02694-w) | 基准 | 在共同数据集上比较细胞注释、降噪、降维和批次整合等任务。 | [分任务排行榜](https://openproblems.bio/benchmarks/)列出数据、指标和版本。 |
| [scIB](https://github.com/theislab/scib) | 基准 | 同时评价批次混合程度与细胞类型、发育轨迹等生物学信息的保留程度。 | [指标实现](https://github.com/YosefLab/scib-metrics)与原研究的分析程序分别维护。 |
| [DANCE](https://github.com/OmicsML/dance) | 基准 | 在统一的数据划分下比较细胞注释、聚类及多模态整合方法。 | 仓库按任务列出数据及参考结果。 |
| [omnideconv · Genome Biology 2026](https://doi.org/10.1186/s13059-026-03955-w) | 基准 | 从组织整体表达量估计不同细胞的比例，对照已知组成计算偏差。 | [deconvBench](https://github.com/omnideconv/deconvBench) 提供比较程序。 |
| [SCMBench · Nature Communications 2026](https://doi.org/10.1038/s41467-026-72570-x) | 基准 | 比较 23 种方法整合多组学数据的准确性及识别生物标志物的能力。 | [代码和数据说明](https://github.com/ml4bio/SCMBench) |
| [环境 RNA 污染校正 · Nature Communications 2026](https://doi.org/10.1038/s41467-026-77458-4) | 研究 | 在模拟数据和实验数据上比较背景信号去除程度及真实表达量的保留情况。 | [数据和分析程序](https://github.com/nieyage/Benchmarking_Ambient_RNA) |
| [LongBench · Nature Methods 2026](https://doi.org/10.1038/s41592-026-03353-x) | 资料 | 八种人肺癌细胞系的配对测序资料，用于比较转录本异构体的识别和定量。 | [配对数据和外源标准品](https://github.com/mritchielab/LongBench.io)，GEO 编号为 GSE303762。 |
| [单细胞分析智能体 · Genome Biology 2026](https://doi.org/10.1186/s13059-026-03998-z) | 基准 | 50 项实际分析任务，分别考查程序执行、知识运用、协作和结果质量。 | [任务数据与评分程序](https://github.com/lyyang01/bioagent-benchmark) |

<a id="spatial"></a>

## 空间组学与组织成像

同一组织可制成相邻切片，用于比较不同平台的检测结果。跨切片分析还涉及空间位置对齐与组织区域划分。

| 名称与出处 | 类型 | 评测任务与比较方法 | 资料与获取方式 |
| --- | --- | --- | --- |
| [人类肿瘤空间转录组平台比较 · Nature Communications 2025](https://doi.org/10.1038/s41467-025-64292-3) | 研究 | 比较四种平台在同类肿瘤组织上的转录本检出、定位和细胞分辨能力。 | [BioImage Archive 图像存档](https://www.ebi.ac.uk/biostudies/bioimages/studies/S-BIAD1900)，编号 S-BIAD1900。 |
| [石蜡包埋组织成像评测 · Nature Communications 2025](https://doi.org/10.1038/s41467-025-64990-y) | 研究 | 用肿瘤和正常组织芯片的连续切片，比较三种平台的检测灵敏度与特异性。 | [评测程序](https://github.com/broadinstitute/ist_benchmarking) |
| [SpatialBenchVisium · Genome Biology 2025](https://doi.org/10.1186/s13059-025-03543-4) | 资料 | 利用重复样本，比较组织分区、空间变异基因识别和细胞组成估计。 | [数据索引和分析代码](https://github.com/mritchielab/SpatialBenchVisium) |
| [iSTBench · Genome Biology 2025](https://doi.org/10.1186/s13059-025-03796-z) | 基准 | 在 19 个数据集上比较 12 种多切片整合方法，检验对齐误差如何影响后续分析。 | [四类任务的比较程序](https://github.com/bm2-lab/iSTBench) |
| [空间转录组细胞分割 · Nature Methods 2026](https://doi.org/10.1038/s41592-026-03272-x) | 研究 | 在五种技术产生的 15 套数据上，比较仅用图像、仅用表达数据和联合分割的方法。 | [11 种方法的比较程序](https://github.com/TranslationalBioinformaticsUnit/Benchmarking-SegmentationMethods-ST) |
| [ST-CNABench · Nature Communications 2026](https://doi.org/10.1038/s41467-026-77500-5) | 基准 | 比较九种拷贝数改变推断方法，覆盖六类肿瘤的 69 张切片。 | [数据来源与评价程序](https://github.com/YangLabHKUST/ST-CNABench) |
| [SpaBEAT · Genome Biology 2026](https://doi.org/10.1186/s13059-026-04281-x) | 基准 | 校正空间表达数据中的批次效应，检查组织空间结构能否保留。 | [代码和复现实验](https://github.com/sduhoulab/SpaBEAT) |

<a id="micro"></a>

## 显微图像与数字病理

单个细胞的边界、病灶所在的图块和整张切片的诊断对应不同层级的标注。同一患者的图块应分在同一数据子集。

| 名称与出处 | 类型 | 评测任务与比较方法 | 资料与获取方式 |
| --- | --- | --- | --- |
| [Broad Bioimage Benchmark Collection](https://bbbc.broadinstitute.org/) | 资料 | 分任务比较显微图像中的细胞计数、目标定位与分割结果。 | 按子库查看图像、参照标注和引用要求。 |
| [Cell Tracking Challenge](https://celltrackingchallenge.net/) | 竞赛 | 对照逐帧掩膜和细胞谱系，分开评价分割、追踪及分裂事件识别。 | 竞赛页提供训练资料、指标与排行榜。 |
| [LIVECell](https://github.com/sartorius-research/LIVECell) | 资料 | 在无标记相差显微图像上区分相互接触的细胞，按细胞系比较实例分割结果。 | 仓库提供图像和标注下载说明。 |
| [NeurIPS 2022 Cell Segmentation](https://github.com/JunMa11/NeurIPS-CellSeg) | 竞赛 | 比较细胞分割算法在不同成像方式与组织来源上的表现。 | 作者提供基线模型和提交示例。 |
| [三维肝组织显微成像 · Scientific Data 2026](https://doi.org/10.1038/s41597-026-08208-w) | 资料 | 结合实测和模拟的多光子图像，按组织结构比较三维图像分析误差。 | [数据说明与分析程序](https://github.com/BioDecodingLab/DenseTissueAnalysis) |
| [PanNuke](https://warwick.ac.uk/fac/cross_fac/tia/data/pannuke/) | 资料 | 为病理切片中的细胞核分割轮廓并分类，分组织和细胞类型评价。 | Warwick 提供分折数据和掩膜说明。 |
| [PatchCamelyon](https://github.com/basveeling/pcam) | 基准 | 判断淋巴结图块中心区域是否有转移癌，按固定测试集比较分类能力。 | 提供图块、标签及数据划分。 |
| [WILDS · Camelyon17](https://github.com/p-lambda/wilds) | 基准 | 按医院划分病理图块，对照同院和跨院测试的转移癌识别率。 | WILDS 中选用 camelyon17 子集。 |
| [PANDA](https://github.com/DIAGNijmegen/panda-challenge) | 竞赛 | 对前列腺穿刺活检切片作癌症分级，与病理医师的 ISUP 分级比较加权一致性。 | 竞赛仓库列出开发集与验证资料来源。 |
| [病理特征提取模型比较 · Nature Biomedical Engineering 2025](https://doi.org/10.1038/s41551-025-01516-3) | 研究 | 用肺、结直肠、胃和乳腺癌的 13 个患者队列，对照 19 种模型的切片级预测。 | TCGA、CPTAC 等队列按来源获取，分析资料见 Zenodo 15749283。 |
| [PathBench · Nature Communications 2026](https://doi.org/10.1038/s41467-026-76004-6) | 基准 | 比较 32 种视觉和病理基础模型在不同组织与任务间的迁移效果。 | [任务、数据和程序](https://github.com/gevaertlab/benchmarking-path-models) |
| [数字病理模型的能耗 · npj Digital Medicine 2024](https://doi.org/10.1038/s41746-024-01397-x) | 研究 | 同时比较诊断表现及训练与推理产生的碳排放。 | 原始全切片图像需向亚琛工业大学病理研究所申请。 |

<a id="drug"></a>

## 分子性质与药物设计

按分子骨架划分数据，可以减少结构相近的分子同时进入训练集和测试集的情况。生成任务还要考查候选分子的多样性与有效性。

| 名称与出处 | 类型 | 评测任务与比较方法 | 资料与获取方式 |
| --- | --- | --- | --- |
| [MoleculeNet · Chemical Science 2018](https://doi.org/10.1039/C7SC02664A) | 基准 | 预测溶解度、毒性等性质。回归任务比较误差，分类任务需按子集选用 ROC-AUC 或 PR-AUC。 | [摘要](https://pubmed.ncbi.nlm.nih.gov/29629118/) · [DeepChem 数据加载器](https://deepchem.readthedocs.io/en/latest/api_reference/moleculenet.html)列出各子集的划分和指标。 |
| [Therapeutics Data Commons · NeurIPS 2021](https://datasets-benchmarks-proceedings.neurips.cc/paper_files/paper/2021/hash/4c56ff4ce4aaf9573aa5dff913df997a-Abstract-round1.html) | 基准 | ADMET 组按分子骨架划分数据，考查吸收、分布、代谢、排泄和毒性。对接组限制评分程序的调用次数。 | [ADMET](https://tdcommons.ai/benchmark/admet_group/overview/) 和 [Docking](https://tdcommons.ai/benchmark/docking_group/overview/) 分别提供任务、数据与评分规则。 |
| [GuacaMol · JCIM 2019](https://doi.org/10.1021/acs.jcim.8b00839) | 基准 | 分布学习任务比较生成分子集与参考分子集的结构和性质分布。目标导向任务考查能否满足预设条件。 | [摘要](https://pubmed.ncbi.nlm.nih.gov/30887799/) · [评测程序与参考数据说明](https://github.com/BenevolentAI/guacamol) |
| [MOSES · Frontiers in Pharmacology 2020](https://doi.org/10.3389/fphar.2020.565644) | 基准 | 结合有效性、唯一性、新颖性和内部多样性，检查生成结果是否集中在少数相似结构上。 | [数据划分和指标实现](https://github.com/molecularsets/moses) |
| [PoseBusters · Chemical Science 2024](https://doi.org/10.1039/D3SC04185A) | 基准 | 在对接位置偏差之外，检查键长、几何构型及原子间碰撞。可单独统计位置接近参考结构但未通过物理检查的样本。 | [摘要](https://pubmed.ncbi.nlm.nih.gov/38425520/) · [检查工具与数据说明](https://github.com/maabuu/posebusters) |
| [分子性质预测评测 · JCTC 2026](https://doi.org/10.1021/acs.jctc.5c02081) | 研究 | 在量子化学、理化性质、生理和生物物理任务中比较模型，考察训练集和测试集的划分对结果的影响。 | [数据、运行脚本和实验配置](https://github.com/Zongru-Li/Survey-and-Benchmarks-of-DL-for-Molecular-Property-Prediction-in-the-Foundation-Model-Era) |

<a id="causal"></a>

## 临床试验、疗效与药物安全

真实患者只能观察到实际接受治疗后的结局。半模拟研究保留患者的协变量，另行生成已知治疗效应的结局，供估计结果核对。

| 名称与出处 | 类型 | 评测任务与比较方法 | 资料与获取方式 |
| --- | --- | --- | --- |
| [Trial Outcome Prediction](https://github.com/futianfan/clinical-trial-outcome-prediction) | 基准 | 根据试验设计、药物和疾病资料预测试验成败，按临床试验分期比较。 | HINT 仓库提供 TOP 数据和基线模型。 |
| [ACIC 2016](https://github.com/vdorie/aciccomp) | 竞赛 | 在多种模拟情形下估计平均治疗效应，比较估计偏差和区间覆盖率。 | aciccomp2016 提供竞赛数据和 R 工具。 |
| [IHDP 半模拟评测](https://github.com/AMLab-Amsterdam/CEVAE) | 基准 | 以早期干预项目的受试者特征为基础，比较个体治疗效应估计误差。 | CEVAE 提供重复实验。[CATENets](https://github.com/AliciaCurth/CATENets) 收录其他比较方法。 |
| [OHDSI MethodEvaluation](https://github.com/OHDSI/MethodEvaluation) | 基准 | 用药物与结局的已知对照关系评价相对风险估计，比较误报率和置信区间覆盖率。 | 提供参考集和评价程序，观察性数据库另行取得。 |
| [TREC Clinical Trials 2022](https://www.trec-cds.org/2022.html) | 竞赛 | 根据患者病史检索临床试验，比较符合入选条件的试验在结果中的排名。 | 赛道提供病例主题、试验集合和相关性判断。 |
| [TREC Precision Medicine 2019](https://www.trec-cds.org/2019.html) | 竞赛 | 根据疾病和基因信息查找文献与试验，分别比较两类检索结果。 | 归档页提供检索题目、评判资料及历届结果。 |

<a id="imaging"></a>

## 影像重建与器官分割

重建研究比较从原始采样信号恢复的图像与参考图像。分割研究比较解剖边界，通常同时报告重叠程度和表面距离。

| 名称与出处 | 类型 | 评测任务与比较方法 | 资料与获取方式 |
| --- | --- | --- | --- |
| [fastMRI](https://github.com/facebookresearch/fastMRI) | 基准 | 从欠采样磁共振信号重建膝关节或脑部图像，按加速倍数比较结构相似性。 | 仓库提供基线和评测代码，原始数据另行申请。 |
| [Medical Segmentation Decathlon](https://medicaldecathlon.com/) | 竞赛 | 用同一套方法完成十项不同器官、病灶及成像方式的分割任务。 | 赛题页提供训练集及各任务的评价标准。 |
| [BraTS 2020](https://www.med.upenn.edu/cbica/brats2020/) | 竞赛 | 从多序列脑 MRI 勾画肿瘤整体、核心与强化区域，分别报告重叠率及边界距离。 | 宾夕法尼亚大学保留当届任务和数据申请说明。 |
| [KiTS23](https://kits-challenge.org/kits23/) | 竞赛 | 在腹部 CT 上区分肾脏、肿瘤和囊肿，比较体积重叠率和表面距离。 | 竞赛页链接至标注规则、数据与程序。 |
| [TotalSegmentator](https://github.com/wasserth/TotalSegmentator) | 资料 | 以多器官 CT 标注为参照，比较各解剖结构的分割表现，单列小器官。 | 仓库区分训练资料、测试资料和模型版本。 |
| [MedMNIST v2](https://github.com/MedMNIST/MedMNIST) | 基准 | 按固定划分比较二维和三维医学图像分类，分别报告各子集的 AUC 和准确率。 | 项目列出各子集原始来源、预处理及下载地址。 |

<a id="radiology"></a>

## 放射诊断与乳腺筛查

胸片上是否有异常、异常在何处、整次检查的诊断是否正确，需要不同的参照标注。以下竞赛链接指向相应年份，数据获取条件以归档页为准。

| 名称与出处 | 类型 | 评测任务与比较方法 | 资料与获取方式 |
| --- | --- | --- | --- |
| [CheXpert](https://stanfordmlgroup.github.io/competitions/chexpert/) | 基准 | 比较胸片多标签分类，核对对不确定标签的不同处理如何影响 AUC。 | 斯坦福发布任务说明和放射科医师标注的验证标准。 |
| [VinDr-CXR](https://physionet.org/content/vindr-cxr/1.0.0/) | 资料 | 同时比较局部病灶定位与整张胸片的诊断分类。 | PhysioNet 认证后按协议获取影像和放射科医师标注。 |
| [CXR-LT](https://physionet.org/content/cxr-lt-iccv-workshop-cvamd/2.0.0/) | 竞赛 | 在类别分布不均衡的胸片上识别少见征象，比较各类平均精度和零样本分类。 | PhysioNet 提供不同赛季的标签，影像另取 MIMIC-CXR。 |
| [RSNA 2018 · 肺炎](https://www.rsna.org/artificial-intelligence/ai-image-challenge/rsna-pneumonia-detection-challenge-2018) | 竞赛 | 在胸片上标出肺部阴影，按不同重叠阈值统计检出和误报。 | RSNA 提供竞赛资料和标注说明。 |
| [RSNA 2020 · 肺栓塞](https://www.rsna.org/artificial-intelligence/ai-image-challenge/rsna-pe-detection-challenge-2020) | 竞赛 | 在 CT 肺动脉造影中判断栓塞，分别评价单层图像和整次检查。 | 竞赛页列出影像来源与比赛资料。 |
| [RSNA 2019 · 颅内出血](https://www.rsna.org/artificial-intelligence/ai-image-challenge/rsna-intracranial-hemorrhage-detection-challenge-2019) | 竞赛 | 从头颅 CT 识别急性出血及亚型，比较多标签概率预测。 | 提供数据说明及获奖方法。 |
| [RSNA 2025 · 颅内动脉瘤](https://www.rsna.org/artificial-intelligence/ai-image-challenge/intracranial-aneurysm-detection-ai-challenge) | 竞赛 | 在 13 个解剖位置判断动脉瘤，比较总体及各部位的检出能力。 | 赛题页说明多种成像资料与参考标注。 |
| [RSNA 2023 · 腹部创伤](https://www.rsna.org/artificial-intelligence/ai-image-challenge/abdominal-trauma-detection-ai-challenge) | 竞赛 | 从腹部 CT 判断多器官损伤及严重程度，单列重伤漏诊。 | 赛题页列出损伤类别和判定依据。 |
| [VinDr-Mammo](https://physionet.org/content/vindr-mammo/1.0.0/) | 资料 | 对照影像科医师标注，评价病灶定位、乳腺密度与 BI-RADS 分类。 | 在 PhysioNet 接受数据使用条款后获取。 |
| [RSNA 2023 · 筛查性乳腺摄影](https://www.rsna.org/artificial-intelligence/ai-image-challenge/screening-mammography-breast-cancer-detection-ai-challenge) | 竞赛 | 综合同侧乳房的多幅影像预测癌症，按乳房统计检出与误报。 | 竞赛页列出筛查资料与癌症判定依据。 |

<a id="msk"></a>

## 骨科影像与骨龄

骨龄估计以月为单位计算误差。脊柱和关节研究常按椎体、节段或具体结构分别计分。

| 名称与出处 | 类型 | 评测任务与比较方法 | 资料与获取方式 |
| --- | --- | --- | --- |
| [RSNA 2017 · 儿童骨龄](https://www.rsna.org/artificial-intelligence/ai-image-challenge/rsna-pediatric-bone-age-challenge-2017) | 竞赛 | 根据手部 X 线片估计骨龄，与专家给出的月龄比较绝对误差。 | 竞赛归档页提供资料来源和结果。 |
| [RSNA 2022 · 颈椎骨折](https://www.rsna.org/artificial-intelligence/ai-image-challenge/cervical-spine-fractures-ai-detection-challenge-2022) | 竞赛 | 分别判断颈椎 C1 至 C7 是否骨折，并给出患者层面的预测。 | 赛题页提供数据和判读规则。 |
| [RSNA 2024 · 腰椎退变](https://www.rsna.org/artificial-intelligence/ai-image-challenge/lumbar-spine-degenerative-classification-ai-challenge) | 竞赛 | 在腰椎 MRI 上按节段和侧别判断椎管、椎间孔等部位的狭窄程度。 | 赛题页介绍影像序列和分级方式。 |
| [MRNet](https://stanfordmlgroup.github.io/competitions/mrnet/) | 基准 | 判断膝关节 MRI 是否异常，并识别前交叉韧带及半月板撕裂。 | 斯坦福提供任务说明和数据申请入口。 |
| [RSNA 2026 · 膝关节 MRI](https://www.rsna.org/artificial-intelligence/ai-image-challenge/knee-mri-ai-challenge) | 竞赛 | 对膝关节多种异常分别作出判断，比较不同病变的识别率。 | 竞赛归档页列出异常类型和获奖团队。 |

<a id="special"></a>

## 眼科、皮肤科与口腔医学

同一种病可有不同的参照标准。例如皮肤病可按病理结果核对，眼底病还可比较病灶位置和分级。

| 名称与出处 | 类型 | 评测任务与比较方法 | 资料与获取方式 |
| --- | --- | --- | --- |
| [IDRiD](https://ieee-dataport.org/open-access/indian-diabetic-retinopathy-image-dataset-idrid) | 资料 | 分割糖尿病视网膜病变病灶，判断病变等级并定位眼底解剖标志。 | IEEE DataPort 提供分任务资料。 |
| [MIRAGE 视网膜评测 · npj Digital Medicine 2025](https://doi.org/10.1038/s41746-025-01852-3) | 基准 | 在光学相干断层扫描和扫描激光眼底图像上分别比较分类和分割。 | [评测代码及数据说明](https://github.com/j-morano/MIRAGE) |
| [ERDES · Scientific Data 2026](https://doi.org/10.1038/s41597-026-07453-3) | 基准 | 根据眼部超声视频判断视网膜脱离及黄斑是否受累。 | [视频数据说明及基线](https://github.com/OSUPCVLab/ERDES) |
| [FairVision](https://github.com/Harvard-Ophthalmology-AI-Lab/FairVision) | 基准 | 比较青光眼等眼病的筛查结果，按人口学分组核查漏诊和误报。 | 项目提供标注定义，数据按 CC BY-NC-ND 4.0 许可使用。 |
| [ISIC Challenge](https://challenge.isic-archive.com/) | 竞赛 | 历届任务涵盖皮肤病灶分割、分类和全身摄影中的皮肤癌筛查。 | [分年度数据与标注](https://challenge.isic-archive.com/data/)，不同年份可能共用图像。 |
| [Diverse Dermatology Images](https://ddi-dataset.github.io/) | 资料 | 以病理诊断为参照，比较不同肤色人群的良恶性病变识别率。 | 斯坦福项目页提供使用条件和数据说明。 |
| [Fitzpatrick17k](https://github.com/mattgroh/fitzpatrick17k) | 资料 | 按 Fitzpatrick 皮肤分型比较多种皮肤病的分类表现。 | 仓库提供图像索引及人工分型，原图来自不同图谱。 |
| [3DTeethSeg 2022](https://github.com/abenhamadou/3DTeethSeg_MICCAI_Challenges) | 竞赛 | 在三维口内扫描上分开相邻牙齿，并核对每颗牙的编号。 | Teeth3DS 提供网格、标注和训练测试划分。 |
| [DOLCHID · Scientific Data 2026](https://doi.org/10.1038/s41597-026-07112-7) | 资料 | 用 262 对锥形束 CT 与病理切片比较牙源性病变分类，对照术后病理结果。 | [图像与标注获取说明](https://github.com/ZimoHZM/DOLCHID) |
| [COde · Scientific Data 2026](https://doi.org/10.1038/s41597-026-07342-9) | 资料 | 根据口内照片、放射影像和就诊资料生成口腔检查报告。 | [数据卡与预处理说明](https://github.com/zirak-ai/COde)含完整数据入口。 |

<a id="ultrasound"></a>

## 超声测量与产科影像

从图像定位解剖标志后，可以直接比较角度、射血分数等临床测量值。

| 名称与出处 | 类型 | 评测任务与比较方法 | 资料与获取方式 |
| --- | --- | --- | --- |
| [EchoNet-Dynamic](https://echonet.github.io/dynamic/) | 基准 | 在超声心动图视频上勾画左心室并估计射血分数，计算绝对误差。 | 项目提供视频、轮廓及基线程序的获取说明。 |
| [IUGC 2025 · Medical Image Analysis 2026](https://europepmc.org/article/MED/41604894) | 竞赛 | 在分娩期超声上定位耻骨联合和胎头，计算胎头进展角的测量误差。 | 论文说明多中心图像标注和参赛结果。 |
| [剖宫产瘢痕缺损分割 · Scientific Data 2026](https://doi.org/10.1038/s41597-026-08213-z) | 资料 | 用经阴道超声图像勾画瘢痕缺损，与像素级标注比较。 | 186 名患者的图像与视频存于 Zenodo，记录号 17789273。 |
| [腰椎超声采集比较 · Scientific Data 2025](https://doi.org/10.1038/s41597-025-06047-9) | 资料 | 以 CT 为参照，对照机器人采集和手持采集的腰椎超声定位结果。 | 论文介绍 63 名受试者的配对检查和配准方式。 |

<a id="rt"></a>

## 放射治疗计划

勾画靶区时比较边界和体积。评价剂量预测时，还要比较肿瘤与危及器官实际接受的剂量分布。

| 名称与出处 | 类型 | 评测任务与比较方法 | 资料与获取方式 |
| --- | --- | --- | --- |
| [OpenKBP](https://github.com/ababier/open-kbp) | 竞赛 | 根据头颈部 CT 和结构轮廓预测三维剂量，比较体素误差和剂量体积指标。 | 仓库提供训练资料说明和评分代码。 |
| [SegRap 2023 · Medical Image Analysis 2025](https://europepmc.org/article/MED/39756265) | 竞赛 | 在平扫和增强 CT 上分割鼻咽癌大体肿瘤及危及器官。 | [赛题与提交程序](https://github.com/HiLab-git/SegRap2023) |
| [SegRap 2025 · Medical Image Analysis 2026](https://europepmc.org/article/MED/42114199) | 竞赛 | 在多中心资料上评价鼻咽癌大体肿瘤和淋巴结临床靶区的勾画。 | [竞赛页](https://hilab-git.github.io/SegRap2025_Challenge/)列出新任务、数据和评分规则。 |
| [LUND-PROBE · Scientific Data 2025](https://pmc.ncbi.nlm.nih.gov/articles/PMC11992069/) | 资料 | 对照前列腺癌患者的 MRI、合成 CT、靶区轮廓和剂量分布，比较自动计划。 | [432 名患者的数据说明与读取程序](https://github.com/jamtheim/LUND-PROBE) |

<a id="surgery"></a>

## 手术视频、机器人与术后随访

手术阶段按时间段标注，器械动作可细分到一次操作。比较不同术者的表现时，宜按术者划分训练和测试资料。

| 名称与出处 | 类型 | 评测任务与比较方法 | 资料与获取方式 |
| --- | --- | --- | --- |
| [Cholec80](https://camma.unistra.fr/datasets/) | 资料 | 从腹腔镜胆囊切除视频识别手术阶段与出现的器械，按阶段统计识别结果。 | 在 CAMMA 数据目录查阅申请说明。 |
| [CholecT50](https://github.com/CAMMA-public/cholect50) | 基准 | 联合识别器械、动作和作用对象，比较三者同时正确时的平均精度。 | 项目说明与 Cholec80 共用的视频及标注版本。 |
| [Endoscapes](https://github.com/CAMMA-public/Endoscapes) | 资料 | 结合器械和解剖结构分割，判断胆囊切除术的关键安全视野是否达标。 | 提供不同标注密度的子集与基线。 |
| [SAGES Critical View of Safety · Medical Image Analysis 2026](https://europepmc.org/article/MED/43111142) | 竞赛 | 根据专家对 1,000 段手术视频的判读，评价安全视野各项条件的识别结果。 | 论文介绍多机构共识标注和参赛结果。 |
| [Cataract-LMM · Scientific Data 2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC13473647/) | 基准 | 在白内障手术视频上识别手术阶段、分割器械、追踪交互并评估操作技能。 | [视频与标注](https://huggingface.co/datasets/mjahmadi/Cataract-LMM) · [评测代码](https://github.com/MJAHMADEE/Cataract-LMM) |
| [JIGSAWS](https://cirl.lcsr.jhu.edu/research/hmm/datasets/jigsaws_release/) | 资料 | 结合机器人运动轨迹与手术视频，分割缝合、打结等操作中的手势并评估熟练度。 | 约翰斯·霍普金斯大学提供下载与评价协议。 |
| [SurgRIPE · Medical Image Analysis 2025](https://europepmc.org/article/MED/40541088) | 竞赛 | 从图像估计手术机器人器械的空间位置和朝向，核对位姿误差。 | 论文说明参考位姿、遮挡情况与竞赛结果。 |
| [SurRoL](https://github.com/linhongbin-ws/SurRoL) | 基准 | 在机器人手术模拟环境中比较抓取、转移等任务的成功率。 | 提供仿真环境和强化学习基线。 |
| [SurgWound-Bench · npj Digital Medicine 2026](https://doi.org/10.1038/s41746-026-02791-3) | 基准 | 对照三名外科医师标注的 686 张伤口照片，逐项判断术后伤口特征。 | [SurgWound 数据页](https://huggingface.co/datasets/xuxuxuxuxu/SurgWound) |

<a id="ehr"></a>

## 电子病历、重症监护与预后

预后模型需注明观察截止时刻和预测时限。比较脓毒症预警时，提前多久报警会改变评分。

| 名称与出处 | 类型 | 评测任务与比较方法 | 资料与获取方式 |
| --- | --- | --- | --- |
| [MIMIC-III Benchmarks](https://github.com/YerevaNN/mimic3-benchmarks) | 基准 | 从重症病历预测院内死亡、病情恶化、住院时长和临床表型。 | 仓库提供四项任务的构建程序，原始病历须获授权。 |
| [EHRSHOT · NeurIPS 2023](https://github.com/som-shahlab/ehrshot-benchmark) | 基准 | 用 6,739 名患者的纵向记录比较少样本学习，覆盖 15 项任务。 | 项目页链接到 Redivis，词表和病历的使用条件分别列明。 |
| [HiRID-ICU-Benchmark](https://github.com/ratschlab/HIRID-ICU-Benchmark) | 基准 | 利用高时间分辨率监护记录预测循环或呼吸衰竭及尿量。 | 须按 HiRID 使用条件获取原始资料，仓库提供任务定义。 |
| [Yet Another ICU Benchmark](https://github.com/rvandewater/YAIB) | 基准 | 按相同任务定义比较美国、瑞士和荷兰重症数据库中的预测表现。 | 按来源申请 MIMIC、eICU、HiRID 和 AUMCdb。 |
| [PhysioNet 2012 · 院内死亡](https://physionet.org/content/challenge-2012/1.0.0/) | 竞赛 | 根据入住重症监护室后最初 48 小时的记录预测院内死亡，比较分类与风险校准。 | 提供病例、结局和评分程序。 |
| [WiDS Datathon 2020](https://physionet.org/content/widsdatathon2020/1.0.0/) | 竞赛 | 根据入住 ICU 后首日的信息预测院内死亡，按医院比较区分度。 | 在 PhysioNet 接受使用条款后取得数据。 |
| [PhysioNet 2019 · 脓毒症预警](https://physionet.org/content/challenge-2019/1.0.0/) | 竞赛 | 逐小时预测脓毒症，按报警时间对提前预警、迟报、漏报和误报计分。 | 训练数据和效用评分程序可下载。 |
| [PhysioNet 2023 · 心脏骤停后预后](https://moody-challenge.physionet.org/2023/) | 竞赛 | 结合脑电和临床资料预测神经功能结局，在假阳性率不超过 5% 时比较灵敏度。 | 提供训练资料、评测代码与按医院设阈值的说明。 |
| [pycox 生存分析](https://github.com/havakv/pycox) | 基准 | 在有删失的随访资料上比较生存概率，报告时间依赖一致性指数和 Brier 评分。 | 项目分别列出 SUPPORT、METABRIC 等真实队列和模拟数据。 |

<a id="signal"></a>

## 心电、心音与床旁监护

从连续波形中检出心搏、判断整段记录的心律、决定是否报警，分别按心搏、记录和报警事件计分。

| 名称与出处 | 类型 | 评测任务与比较方法 | 资料与获取方式 |
| --- | --- | --- | --- |
| [MIT-BIH Noise Stress Test Database](https://physionet.org/content/nstdb/1.0.0/) | 资料 | 基线漂移、肌电干扰及电极移动对心电检测的影响。比较不同信噪比下心搏检测的漏检率和误检率。 | PhysioNet 提供噪声记录和受干扰的心电记录，另见[原始心律失常库](https://physionet.org/content/mitdb/1.0.0/)。 |
| [PhysioNet/CinC 2011](https://physionet.org/content/challenge-2011/1.0.0/) | 竞赛 | 判断移动采集的十二导联心电图是否需要重录。可分别统计误拒合格记录和接受不合格记录的比例。 | 竞赛页提供心电记录和质量判定规则。 |
| [PhysioNet/CinC 2015](https://physionet.org/content/challenge-2015/1.0.0/) | 竞赛 | 结合心电、动脉压或光电容积脉搏波判断重症监护中的心律失常报警。评价减少误报的同时是否漏掉真实报警。 | 竞赛页提供多通道记录、评分说明及部分参赛代码。 |
| [BenchECG · npj Digital Medicine 2026](https://doi.org/10.1038/s41746-026-03196-y) | 基准 | 在 8 个数据集、10 类任务上评估心电基础模型，比较不同信号及患者群体上的表现。 | [评测代码](https://github.com/dlaskalab/bench-xecg)，原始记录按各数据源的条件取得。 |
| [Beyond the lab · Brain Informatics 2025](https://link.springer.com/article/10.1186/s40708-025-00290-x) | 研究 | 24 名参与者分别佩戴 Emotiv EPOC X、Muse S 和 Mindtooth Touch，观看视频、执行多项任务并模拟驾驶。比较脑电伪迹、功率谱密度的稳定性与脑力负荷估计结果。 | 原始数据可向通讯作者申请。 |
| [PhysioNet 2013 · 胎儿心电](https://physionet.org/content/challenge-2013/1.0.0/) | 竞赛 | 从母体腹部记录估计胎儿心率与逐搏间期，核对时间误差。 | 提供多通道信号和参考标记。 |
| [PhysioNet 2014 · 多通道心搏检测](https://physionet.org/content/challenge-2014/1.0.0/) | 竞赛 | 综合心电与其他监护波形定位心搏，比较灵敏度与阳性预测值。 | 提供信号、标注和评分说明。 |
| [PhysioNet 2016 · 心音分类](https://physionet.org/content/challenge-2016/1.0.0/) | 竞赛 | 区分正常与异常心音，考查噪声及不同采集环境下的识别结果。 | 训练资料和参考分类程序可查。 |
| [PhysioNet 2017 · 房颤识别](https://physionet.org/content/challenge-2017/1.0.0/) | 竞赛 | 从短时单导联心电图区分房颤、正常心律、其他心律及噪声。 | 竞赛页提供标签及 F1 评分办法。 |
| [PhysioNet 2021 · 减少心电导联](https://moody-challenge.physionet.org/2021/) | 竞赛 | 对照十二导联和较少导联的诊断结果，按诊断间的临床相似性加权。 | 提供各导联组合、训练资料和评价代码。 |
| [PhysioNet 2022 · 心脏杂音](https://moody-challenge.physionet.org/2022/) | 竞赛 | 综合不同听诊位置的心音，判断杂音及临床检查结果，分别比较准确性和转诊代价。 | 提供训练集和两项任务的计分程序。 |
| [PhysioNet 2024 · 纸质心电图](https://moody-challenge.physionet.org/2024/) | 竞赛 | 把心电图图像恢复成波形并判读，数字化按信噪比、分类按宏平均 F1 计分。 | 提供图像生成、波形重建和分类示例。 |
| [PhysioNet 2025 · 查加斯病筛查](https://moody-challenge.physionet.org/2025/) | 竞赛 | 按心电图预测风险排序，统计风险最高的 5% 人群覆盖了多少确诊病例。 | 竞赛页说明训练集来源与测试集评分规则。 |
| [BIDMC PPG and Respiration](https://physionet.org/content/bidmc/1.0.0/) | 资料 | 从脉搏波估计呼吸频率，与人工标注的呼吸时间比较。 | PhysioNet 提供同步生理信号与双人标注。 |

<a id="neuro"></a>

## 睡眠、神经系统与脑机接口

睡眠分期按短时间窗判读，癫痫监测按发作事件计数。长程记录宜同时报告每小时误报次数。

| 名称与出处 | 类型 | 评测任务与比较方法 | 资料与获取方式 |
| --- | --- | --- | --- |
| [Sleep-EDF Expanded](https://physionet.org/content/sleep-edfx/1.0.0/) | 资料 | 参照人工睡眠分期，分期别比较脑电分类的 F1 和一致性。 | PhysioNet 提供多导睡眠记录和分期文件。 |
| [Apnea-ECG](https://physionet.org/content/apnea-ecg/1.0.0/) | 基准 | 从夜间心电判断睡眠呼吸暂停，分别按分钟和整夜记录比较结果。 | 提供逐分钟标签与部分呼吸信号。 |
| [PhysioNet 2018 · 睡眠觉醒](https://physionet.org/content/challenge-2018/1.0.0/) | 竞赛 | 定位睡眠中非呼吸暂停相关的觉醒片段，比较精确率－召回率曲线下面积。 | 提供多导睡眠图和评分程序。 |
| [慢性失眠患者睡眠分期 · J Sleep Res 2025](https://pmc.ncbi.nlm.nih.gov/articles/PMC12592834/) | 研究 | 对照 904 名患者的多导睡眠记录，比较五种自动分期方法的混淆矩阵和 F1。 | 患者资料须向通讯作者申请。 |
| [PhysioNet 2026 · 认知障碍筛查](https://moody-challenge.physionet.org/2026/) | 竞赛 | 从睡眠检查中筛查认知障碍，在年龄接近的受试者之间计算区分度。 | 官方页列出年龄条件 AUC 的定义和测试方法。 |
| [CHB-MIT](https://physionet.org/content/chbmit/1.0.0/) | 资料 | 根据儿童头皮脑电定位癫痫发作，核对检出率、起始时间偏差和误报次数。 | PhysioNet 公开记录及发作起止时间。 |
| [EEG Motor Movement/Imagery](https://physionet.org/content/eegmmidb/1.0.0/) | 资料 | 从脑电中区分实际运动与想象运动，比较同一人和跨受试者分类。 | PhysioNet 提供任务说明和事件标记。 |
| [BCI Competition IV](https://www.bbci.de/competition/iv/) | 竞赛 | 按赛题比较运动想象分类、连续运动估计等脑信号解码任务。 | 各子赛题分别提供数据、结果和评分标准。 |
| [MOABB](https://github.com/NeuroTechX/moabb) | 基准 | 用同一套评价程序比较不同脑机接口算法，分开报告跨人和跨次采集的表现。 | 各数据集的许可和下载方式见项目文档。 |
| [Neural Latents Benchmark](https://github.com/neurallatents/nlb_tools) | 基准 | 根据群体神经活动估计留出的神经元信号及后续活动，比较预测似然。 | nlb_tools 提供数据读取和本地评测工具。 |
| [FALCON](https://github.com/snel-repo/falcon-challenge) | 竞赛 | 评估神经解码器跨天使用时的稳定性，比较新采集时段与已有时段的表现。 | 项目提供解码器提交和评分代码。 |
| [TADPOLE](https://github.com/noxtoby/TADPOLE) | 竞赛 | 预测阿尔茨海默病相关诊断、认知量表和脑室体积随时间的变化。 | 代码与[ADNI 随访数据](https://adni.loni.usc.edu/)分开获取，后者须申请。 |

<a id="mental"></a>

## 心理健康与认知评估

语音、访谈转写与量表分数可来自同一受试者的多次访谈。纵向比较时需保留访谈时间。

| 名称与出处 | 类型 | 评测任务与比较方法 | 资料与获取方式 |
| --- | --- | --- | --- |
| [DAIC-WOZ](https://dcapswoz.ict.usc.edu/) | 资料 | 根据访谈语音、文字和面部特征估计抑郁症状严重程度，与量表评分比较。 | 向维护方申请，扩展版另列。 |
| [ADReSS 2020](https://talkbank.org/dementia/ADReSS-2020/) | 竞赛 | 根据自发言语识别认知障碍并估计简易精神状态检查分数。 | DementiaBank 提供申请办法和受试者划分。 |
| [CLEF eRisk](https://erisk.irlab.org/) | 竞赛 | 按时间依次读取网络文本，综合比较风险识别的准确性与发现所需时间。 | 按历届赛题查阅访问协议和评价方法。 |
| [语音日记与抑郁症状 · npj Digital Medicine 2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC12996298/) | 研究 | 对照 284 名德语使用者的 3,151 份周记和贝克抑郁量表，比较语言和声学特征。 | 原始录音和转写不公开。脱敏特征和代码需向通讯作者申请并签署协议。 |
| [WESAD](https://archive.ics.uci.edu/dataset/465/wesad+wearable+stress+and+affect+detection) | 资料 | 结合胸部和腕部传感器记录区分实验诱发的压力、愉悦及基线状态。 | UCI 提供传感器数据、实验时段和标签。 |

<a id="rehab"></a>

## 康复、运动功能与跌倒

冻结步态的起止、足跟着地时刻和多年后有无跌倒对应不同时间尺度。选择步态数据时，还要核对受试者的疾病和年龄。

| 名称与出处 | 类型 | 评测任务与比较方法 | 资料与获取方式 |
| --- | --- | --- | --- |
| [Daphnet Freezing of Gait](https://archive.ics.uci.edu/dataset/245/daphnet+freezing+of+gait) | 资料 | 用可穿戴加速度计识别帕金森病患者的冻结步态，比较检出率和检测延迟。 | UCI 提供传感器位置、原始信号及事件标注。 |
| [Gait in Parkinson’s Disease](https://physionet.org/content/gaitpdb/1.0.0/) | 资料 | 用足底垂直反作用力比较步时、左右对称性和步态变异。 | PhysioNet 提供患者、对照者及临床资料。 |
| [Parkinsons Telemonitoring](https://archive.ics.uci.edu/dataset/189/parkinsons+telemonitoring) | 资料 | 从居家录音估计帕金森病运动及总量表评分，按受试者计算误差。 | UCI 收录重复语音测量和对应分数。 |
| [东南亚老年步态与跌倒随访 · Scientific Data 2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC13139479/) | 资料 | 对照百名老年人的十米快走测量与五年跌倒记录，评价步态指标的预测能力。 | [南洋理工大学数据存档](https://doi.org/10.21979/N9/3Z2N2Z)，许可为 CC BY 4.0。 |
| [不同地形的步态事件检测 · IEEE Trans Neural Syst Rehabil Eng 2025](https://europepmc.org/article/MED/40768473) | 研究 | 用惯性传感器定位步态事件，按地形比较事件检出和时间偏差。 | 论文报告算法及参照测量。 |
| [SDALLE · Scientific Reports 2026](https://doi.org/10.1038/s41598-026-64847-4) | 资料 | 结合肌电和惯性信号，区分步行、慢跑及上下楼，比较同一受试者的分类结果。 | 论文列出 SDALLE 与 ENABL3S 的数据来源。 |
| [三维肌骨步态模拟 · PLOS Computational Biology 2025](https://doi.org/10.1371/journal.pcbi.1012713) | 研究 | 在不同步行条件下，用步态力学、肌肉活动和代谢功率的实测值检验模拟结果。 | [模拟条件和比较程序](https://github.com/MaartenAfschrift/PredSim_gait_conditions) |
| [Learn to Move 2019](https://github.com/stanfordnmbl/osim-rl) | 竞赛 | 在肌骨仿真中控制行走，比较速度与方向跟随误差及肌肉用力代价。 | OpenSim 环境和赛题代码可查。 |

<a id="activity"></a>

## 日常活动、膳食与血糖

活动识别以人工记录为参照。膳食研究还可对照称重结果，血糖研究则要注明连续监测与进餐的时间关系。

| 名称与出处 | 类型 | 评测任务与比较方法 | 资料与获取方式 |
| --- | --- | --- | --- |
| [UCI HAR](https://archive.ics.uci.edu/dataset/240/human+activity+recognition+using+smartphones) | 资料 | 从腰部手机传感器识别六种姿势和动作，按既定受试者划分比较分类表现。 | 提供原始信号、提取特征及训练测试集。 |
| [PAMAP2](https://archive.ics.uci.edu/dataset/231/pamap2+physical+activity+monitoring) | 资料 | 根据不同身体部位的惯性信号和心率识别活动，比较佩戴位置的影响。 | UCI 提供活动协议和逐时标签。 |
| [MHEALTH](https://archive.ics.uci.edu/dataset/319/mhealth+dataset) | 资料 | 联合心电和运动信号识别日常动作，比较增加心电通道后的变化。 | UCI 提供多部位传感记录和动作编号。 |
| [OPPORTUNITY](https://archive.ics.uci.edu/dataset/226/opportunity+activity+recognition) | 资料 | 在连续日常活动中辨认行走、姿态和手势，比较不同时间粒度下的识别率。 | UCI 提供环境和可穿戴传感器标注。 |
| [Nutrition5k](https://github.com/google-research-datasets/Nutrition5k) | 基准 | 根据餐盘视频或深度图估计热量、食物质量和宏量营养素，与称量记录比较。 | 仓库提供图像、配料表和评价代码。 |
| [BIG IDEAs Lab](https://physionet.org/content/big-ideas-glycemic-wearable/1.1.3/) | 资料 | 对照饮食记录、腕部信号和连续血糖测量，比较餐后血糖变化。 | PhysioNet 提供带时间戳的可穿戴记录和饮食日志。 |
| [simglucose](https://github.com/jxx123/simglucose) | 基准 | 在虚拟 1 型糖尿病患者上比较血糖控制算法，统计处于目标范围及低血糖的时间。 | 提供仿真患者、场景与结果分析程序。 |

<a id="public"></a>

## 公共卫生与卫生服务需求

预测住院需求时，同一地区同一周的上报值可能多次修订。复现时应以预测当天能取得的数据为准，并保留预测提前量。

| 名称与出处 | 类型 | 评测任务与比较方法 | 资料与获取方式 |
| --- | --- | --- | --- |
| [CDC FluSight](https://github.com/cdcepi/FluSight-forecast-hub) | 竞赛 | 预测每周流感住院人数及急诊就诊占比，按预测提前量比较区间评分。 | 各季资料记录预测值、目标值和提交时间。 |
| [CDC RSV Forecast Hub](https://github.com/CDCgov/rsv-forecast-hub) | 竞赛 | 预测呼吸道合胞病毒相关住院人数和急诊就诊比例，比较概率预测的校准程度。 | 项目提供逐周记录、地区定义及数据版本。 |
| [Flu MetroCast](https://github.com/reichlab/flu-metrocast) | 竞赛 | 按医疗服务区预测流感就诊需求，比较地区间的误差分布。 | 按赛季查阅预测目标、地理边界与观测值。 |
| [US COVID-19 Forecast Hub](https://github.com/reichlab/covid19-forecast-hub) | 资料 | 将各团队当时提交的概率预测与事后观测值配对，比较单个模型与集成预测。 | 原仓库保存截至 2024 年的历史提交，并链接后续项目。 |
| [DengAI](https://www.drivendata.org/competitions/44/dengai-predicting-disease-spread/page/80/) | 竞赛 | 根据气象及环境资料预测两个城市的每周登革热病例数，比较平均绝对误差。 | DrivenData 提供历史观测与训练标签。 |
| [Flu Shot Learning](https://www.drivendata.org/competitions/66/flu-shot-learning/) | 竞赛 | 根据健康调查分别估计甲型 H1N1 和季节性流感疫苗接种概率，比较两项 AUC。 | 在 DrivenData 按竞赛规则领取调查资料。 |

<a id="environment"></a>

## 环境暴露、饮水与食品卫生

地面监测站和现场检查可为遥感估计及风险排序提供参照。按地点留出测试集，可以检验模型能否推广到其他社区。

| 名称与出处 | 类型 | 评测任务与比较方法 | 资料与获取方式 |
| --- | --- | --- | --- |
| [NASA Airathon](https://github.com/DRIVENDATAorg/nasa-airathon) | 竞赛 | 根据遥感与地理资料估计每日近地面 PM₂.₅ 和二氧化氮浓度，与地面监测值比较。 | 主办方公开两个赛道的获奖代码。 |
| [北京多站点空气质量](https://archive.ics.uci.edu/dataset/501/beijing+multi+site+air+quality+data) | 资料 | 以各站逐小时观测为参照，比较污染物浓度预测或监测缺失值插补。 | UCI 提供污染物、气象变量与站点记录。 |
| [Tick Tick Bloom](https://github.com/drivendataorg/tick-tick-bloom) | 竞赛 | 利用卫星图像判断内陆水体有害藻华的严重程度，核对现场采样等级。 | 主办方发布数据说明及获奖方案。 |
| [Pump it Up](https://www.drivendata.org/competitions/7/pump-it-up-data-mining-the-water-table/) | 竞赛 | 根据坦桑尼亚供水点的位置、设施与维护资料，判断供水点能否工作或是否需维修。 | DrivenData 提供设施清单、功能状态与计分规则。 |
| [芝加哥餐饮卫生检查](https://github.com/Chicago/food-inspections-evaluation) | 研究 | 对照实际检查结果，比较按风险安排巡查能提前多少天发现严重违规。 | 市政府发布历史评估、数据与分析程序。 |

<a id="evidence"></a>

## 系统综述与循证医学

系统综述筛选关心漏掉了多少合格研究，也关心达到既定召回率需要阅读多少摘要。

| 名称与出处 | 类型 | 评测任务与比较方法 | 资料与获取方式 |
| --- | --- | --- | --- |
| [SYNERGY](https://github.com/asreview/synergy-dataset) | 资料 | 以系统综述的最终纳入记录为参照，比较不同筛选顺序所需的人工阅读量。 | 仓库说明 SYNERGY 与 SYNERGY+ 的版本及字段。 |
| [EBM-NLP](https://github.com/bwallace/EBM-NLP) | 资料 | 从随机试验摘要标出人群、干预和结局，核对文本边界。 | 公开语料区分众包和专家标注。 |
| [Evidence Inference](https://github.com/jayded/evidence-inference) | 基准 | 根据试验报告判断干预相对对照对指定结局的影响方向，并定位依据。 | 项目提供试验文本、问题及标注。 |
| [MSLR 2022](https://github.com/allenai/mslr-shared-task) | 竞赛 | 综合多篇临床研究生成结论，比较干预效果的方向和证据表述。 | 共享任务提供两个数据集和基线程序。 |
| [SciFact](https://github.com/allenai/scifact) | 基准 | 为科学陈述检索相关摘要，判断其支持或反驳该陈述，并选出证据句。 | 提供语料、专家标注和评价程序。 |
| [BioASQ](https://www.bioasq.org/participate/challenges) | 竞赛 | 按赛道比较医学文献标引、证据检索和生物医学问答。 | 历届训练问题、测试批次及结果分别归档。 |

<a id="coding"></a>

## 医学术语、编码与文本标注

病历中标出疾病名称后，还需区分术语标准化与整份病历编码。前者逐处判断概念，后者为一次就诊分配一组代码。

| 名称与出处 | 类型 | 评测任务与比较方法 | 资料与获取方式 |
| --- | --- | --- | --- |
| [BLURB](https://microsoft.github.io/BLURB/) | 基准 | 在统一任务集上比较医学实体识别、关系抽取、文本分类和问答。 | 排行榜列出子任务与数据来源。 |
| [NCBI Disease Corpus](https://www.ncbi.nlm.nih.gov/research/bionlp/Data/disease/) | 资料 | 在文献摘要中识别疾病名称并映射到标准概念，分别核对边界和概念编号。 | 美国国家医学图书馆提供语料及固定划分。 |
| [MedMentions](https://github.com/chanzuckerberg/MedMentions) | 资料 | 从 PubMed 摘要识别医学概念并链接到 UMLS，比较实体级 F1。 | 仓库区分完整集与 ST21pv 子集。 |
| [i2b2 / n2c2](https://n2c2.dbmi.hms.harvard.edu/data-sets) | 竞赛 | 按历届主题比较临床概念抽取、关系判断、指代消解和去标识化。 | 在哈佛项目页按任务申请相应资料。 |
| [ShARe/CLEF eHealth 2013](https://physionet.org/content/shareclefehealth2013/1.0/) | 竞赛 | 从病历识别和规范化疾病名称，展开临床缩写。 | PhysioNet 认证后可取任务一和二的病历标注。 |
| [SNOMED CT Entity Linking](https://physionet.org/content/snomed-ct-entity-challenge/1.2.1/) | 竞赛 | 把出院小结的文本片段链接到 SNOMED CT，比较概念及对应文字范围。 | PhysioNet 认证后获取数据，另见[获奖方法](https://github.com/DrivenDataorg/snomed-ct-entity-linking)。 |
| [CAML · MIMIC 编码](https://github.com/jamesmullenbach/caml-mimic) | 基准 | 从出院小结预测 ICD 代码，分开比较全部代码和高频代码的宏、微平均 F1。 | 代码公开，须按协议取得相应版本的 MIMIC。 |

<a id="privacy"></a>

## 多中心协作与医疗数据共享

跨机构比较时需保留医院来源。合成数据研究还要检查罕见病例和小样本人群在合成后的代表性。

| 名称与出处 | 类型 | 评测任务与比较方法 | 资料与获取方式 |
| --- | --- | --- | --- |
| [FLamby](https://github.com/owkin/FLamby) | 基准 | 在按机构划分的医学数据上比较各院单独训练、集中训练与联邦学习。 | 项目提供各子集的下载条件和评价脚本。 |
| [MedPerf](https://github.com/mlcommons/medperf) | 平台 | 各机构在本地运行相同的模型和评分程序，比较跨机构表现。 | 平台提供评测定义与运行说明，参与机构管理原始资料。 |
| [PRO-GENE-GEN · Genome Biology 2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC13756914/) | 基准 | 比较合成转录组的下游预测效果、原有生物学差异的保留程度及隐私风险。 | [研究代码及结果](https://github.com/MarieOestreich/PRO-GENE-GEN) |
| [Synthcity](https://github.com/vanderschaarlab/synthcity) | 平台 | 在生存随访和医疗时间序列上比较合成数据的统计一致性、预测效用及隐私指标。 | 提供评价程序和示例，真实队列依各自协议使用。 |

<a id="device"></a>

## 医疗器械设计与验证

Open Knee(s) 提供建立模型所需的解剖结构与实验资料。若要检验模型预测的关节载荷是否准确，Knee Loads 挑战赛提供植入式传感器的测量值。

| 名称与出处 | 类型 | 评测任务与比较方法 | 资料与获取方式 |
| --- | --- | --- | --- |
| [FDA 医疗器械流动模型 · ASAIO Journal 2017](https://doi.org/10.1097/MAT.0000000000000499) | 基准 | 用标准喷嘴和离心血泵比较不同团队的计算流体力学模拟。参照实验测得的流速、压力和溶血数据，检验计算误差。 | [摘要](https://pubmed.ncbi.nlm.nih.gov/28114192/) · [多实验室测速研究](https://doi.org/10.1115/1.4003440)与[溶血实验](https://doi.org/10.1111/aor.12368)。原始数据的统一下载地址待核。 |
| [Open Knee(s) · Annals of Biomedical Engineering 2023](https://doi.org/10.1007/s10439-022-03074-0) | 资料 | 膝关节有限元模型与同一标本的实验资料配套，可比较不同载荷下的运动和变形。 | [SimTK 模型库](https://simtk.org/projects/openknee)，下载条件见各文件说明。 |
| [Grand Challenge to Predict In Vivo Knee Loads · JOR 2012](https://doi.org/10.1002/jor.22023) | 竞赛 | 用步态、地面反作用力和肌电信号估算膝关节内外侧接触力，与植入式传感器的测量值比较。 | [摘要](https://pubmed.ncbi.nlm.nih.gov/22161745/) · [历届竞赛数据和模型](https://simtk.org/projects/kneeloads) |
| [NinaPro · Scientific Data 2014](https://www.nature.com/articles/sdata201453) | 资料 | 用表面肌电识别手部动作，研究肌电假手的控制方法。分别报告同一受试者多次重复动作的识别结果和跨受试者测试结果。 | [各子库和下载条件](https://ninapro.hevs.ch/)，受试者构成与传感器配置随子库而异。 |
| [MyoChallenge 2024 · NeurIPS 2025](https://neurips.cc/virtual/2025/poster/121866) | 竞赛 | 上肢任务模拟人手与假肢传递物体，下肢任务模拟使用假肢在不同地形行走。 | [赛题与环境](https://sites.google.com/view/myosuite/myochallenge/myochallenge-2024) · [MyoSuite](https://github.com/MyoHub/myosuite) |
| [stEVE · Computers in Biology and Medicine 2025](https://doi.org/10.1016/j.compbiomed.2025.110844) | 基准 | 评估血管内介入机器人导航。比较导丝单独导航、主动脉弓解剖变异和双器械配合下的任务成功率。 | [摘要](https://pubmed.ncbi.nlm.nih.gov/40815997/) · [模拟程序](https://github.com/lkarstensen/stEVE) · [三组基准环境](https://github.com/lkarstensen/stEVE_bench) |

<a id="circuit"></a>

## 模拟电路与印制电路板设计

便携式心电仪的放大器设计、供电和电路板布局可参考以下三项通用电子设计基准。

| 名称与出处 | 类型 | 评测任务与比较方法 | 资料与获取方式 |
| --- | --- | --- | --- |
| [AnalogGym · ICCAD 2024](https://doi.org/10.1145/3676536.3697117) | 基准 | 30 种模拟电路拓扑，包括传感前端、放大器、基准电压源、低压差稳压器和锁相环。 | [电路及仿真脚本](https://github.com/CODA-Team/AnalogGym)中部分放大器和稳压器支持开源仿真工具。可在同一工艺条件下比较功耗、增益与带宽。 |
| [AICircuit · NeurIPS 2024 物理科学机器学习研讨会](https://github.com/AvestimehrResearchGroup/AICircuit) | 基准 | 提供模拟与射频电路的参数和仿真结果，比较模型对电路性能的预测。 | 可用于研究可穿戴传感器的放大和无线通信电路。比较时注明电路拓扑和工艺条件。 |
| [PCB-Bench · ICLR 2026](https://iclr.cc/virtual/2026/poster/10009621) | 基准 | 通过文字题、板图和完整工程资料考查元件布局、走线及设计规则的理解。 | [题目与评测程序](https://github.com/digailab/PCB-Bench)可用于考查从原理图识别元件功能、在板图上追踪信号走线的能力。 |

## 收录范围

以任务和参考资料区分条目。竞赛仅更新年份、任务未变时合列。共用部分样本但任务不同的研究分别列出，例如 Cholec80 和 CholecT50。最后一节保留三项通用电子设计基准，便于查找医学传感器的设计工具。各项的获取方式见表中最后一栏，临床大模型的数据另见[临床数据索引](DATASETS.md)。
