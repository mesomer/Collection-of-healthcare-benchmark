# 医学大模型与广义医学评测目录

[English](en/README.md) · [临床大模型](CATALOG.md) · [广义医学](RELATED.md) · [临床数据集](DATASETS.md) · [临床 CSV](benchmarks.csv) · [广义医学 CSV](related.csv) · [检索方法](METHODS.md) · [2024 年版](https://github.com/mesomer/Collection-of-healthcare-benchmark/blob/7f27181547b9f62e07a4303c7ea2e482c3d3eb0f/README.md)

截至 2026 年 12 月 29 日，[临床大模型目录](CATALOG.md)收录 140 项研究和数据资源，侧重医学语言模型、多模态模型与医疗智能体。[广义医学目录](RELATED.md)收录 26 个方向的 184 条记录，涵盖 57 项基准、66 项竞赛及 61 项参考资料、比较研究和评测平台。

## 广义医学

| 研究领域 | 评测方向 |
| --- | --- |
| 基础医学与转化研究 | [人类遗传](RELATED.md#genetics) · [单细胞](RELATED.md#single) · [空间组学](RELATED.md#spatial) · [数字病理](RELATED.md#micro) · [药物设计](RELATED.md#drug) |
| 诊断与治疗 | [影像重建与分割](RELATED.md#imaging) · [放射诊断](RELATED.md#radiology) · [骨科](RELATED.md#msk) · [眼科、皮肤科与口腔](RELATED.md#special) · [超声](RELATED.md#ultrasound) · [放疗](RELATED.md#rt) · [手术](RELATED.md#surgery) |
| 患者监测与康复 | [重症与预后](RELATED.md#ehr) · [心电与监护](RELATED.md#signal) · [睡眠与脑机接口](RELATED.md#neuro) · [心理与认知](RELATED.md#mental) · [康复](RELATED.md#rehab) · [活动与营养](RELATED.md#activity) |
| 人群健康与医学研究 | [公共卫生](RELATED.md#public) · [环境与食品卫生](RELATED.md#environment) · [疗效与药物安全](RELATED.md#causal) · [系统综述](RELATED.md#evidence) |
| 医学信息与工程 | [术语与编码](RELATED.md#coding) · [多中心数据共享](RELATED.md#privacy) · [医疗器械](RELATED.md#device) · [医学电子](RELATED.md#circuit) |

## 临床大模型

目录主要按临床及研究任务编排，医学影像与视频、医学音频与生理信号按资料类型另列。同一份病例可以用来考查不同能力，查阅时可结合目录中的评测方式选择文献。

| 研究方向 | 代表性工作 |
| --- | --- |
| [综合评测](CATALOG.md#g1) | MedHELM、MedBench、CMB |
| [医学考试](CATALOG.md#g2) | MedQA、AfriMed-QA、MedXpertQA |
| [文献检索与循证问答](CATALOG.md#g3) | PubMedQA、MIRAGE、M3Retrieve |
| [病历分析与临床信息提取](CATALOG.md#g4) | BRIDGE、CBLUE、EHR-ChatQA |
| [诊断与治疗决策](CATALOG.md#g5) | DiagnosisArena、MIMIC-CDM、MTBBench |
| [问诊与临床技能考核](CATALOG.md#g6) | CRAFT-MD、MediQ、AgentClinic |
| [健康咨询与患者教育](CATALOG.md#g7) | HealthBench、DischargeSim、HELPMed |
| [医疗智能体](CATALOG.md#g8) | MedAgentBench、MedAgentBoard、MedUIGym |
| [医学影像与视频](CATALOG.md#g9) | GMAI-MMBench、EndoSCOP-V、MedFlowBench |
| [医学音频与生理信号](CATALOG.md#g10) | MedMosaic、HEARTS |
| [医疗安全与偏倚](CATALOG.md#g11) | MEDEC、CSEDB、CLINIC |

中文医学评测中，[CMedTEB](CATALOG.md#b-d121) 比较医学文献的检索和排序，[CMedCalc-Bench](CATALOG.md#b-d116) 逐步核对临床计算，[MedFact](CATALOG.md#b-d117) 将回答拆成单条陈述，逐条查证。

## 医学影像与视频

放射影像问答研究常用 VQA-RAD 和 SLAKE。若需要核对答案所指的病灶，可选带有位置标注的 CXR-QBA。可用 ReXVal 检验自动评分能否反映放射科医生标出的、有临床意义的错误数量。

[MedMultiBench](CATALOG.md#b-d122) 要求联合解读多张影像，例如比较同一患者不同时间的检查结果。[多模态 AMIE](CATALOG.md#b-d140) 把阅片放回问诊过程，考查医生或模型何时向患者索取照片、心电图或临床文书，以及如何结合病史作出判断。

视频研究中，MedVidQA 要求找出教学视频中回答问题的时间段。EndoSCOP-V 围绕消化内镜视频连续提问，后续问题会给出此前的参考答案。

## 如何比较问诊研究

HealthBench 和 MediQ 都有多轮对话，模型能看到的病史却不同。HealthBench 给出已有的对话记录，由模型续答，医生为每例拟定评分标准。MediQ 只给部分信息，模型自己决定接下来问什么、何时作出诊断。若想知道辅助问诊能否帮助患者决定何时就医，可参考 HELPMed 的随机对照试验。研究者记录的是参与者最后做出的判断。

## 医疗智能体的评价指标

以模拟医嘱为例，既要核对目标医嘱，也要查阅同一时段的其他写入记录。假设 100 项任务中有 80 项开出了正确医嘱，其中 6 项还多开了检查。若事先规定不得额外开单，则只有 74 项合格。其余 20 项同样要核查，才能统计全部违规操作。

| 研究问题 | 建议记录 | 比较方法 |
| --- | --- | --- |
| 问诊是否充分 | 关键病史遗漏率、追问轮数、不必要的检查次数 | 同一病例比较一次性提供完整病史与逐步问诊两种方式 |
| 医嘱是否正确执行 | 患者、药品、剂量、重复医嘱、失败后能否恢复 | 从相同的模拟病历开始，逐条比对操作前后的记录 |
| 病情变化后能否修正判断 | 纠正原诊断所需时间、沿用过期信息的次数 | 固定每次就诊时可见的资料，比较能否查阅既往病历的影响 |
| 多个智能体协作有何收益 | 正确率、调用费用和耗时 | 使用同一基础模型，给单模型多次作答的机会，控制总费用 |
| 哪些患者需要转诊 | 应转诊者的漏转率、无需转诊者的误转率 | 由临床医生独立判定转诊指征，与模型建议逐例比对 |
| 结果是否稳定 | 重复运行均成功的病例比例 | 记录每例运行次数及模拟患者和评分模型的版本 |

若一名患者有多次就诊记录，划分训练集和测试集时应以患者为单位。评估写入操作应使用与临床系统隔离的测试环境。

## 更新目录

在 [benchmarks.csv](benchmarks.csv) 中登记评测，在 [datasets.csv](datasets.csv) 中以评测名称关联数据集。每项评测的主要数据记录以 d 加数字编号，关联评测首位填写该项名称。其他使用同一数据的评测以英文分号分隔。共用的原始数据库用英文简称编号。广义医学条目在 [related.csv](related.csv) 中登记，按主要任务选择方向，注明类型、来源和获取方式。运行 `python3 build.py` 生成三份目录。收录标准和检索日期见[检索记录](METHODS.md)。
