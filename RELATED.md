# 药物研发、医疗器械与医学电子评测

[返回首页](README.md) · [临床模型评测](CATALOG.md) · [临床数据集](DATASETS.md)

这里收录药物研发和医疗器械研究中常用的基准、竞赛及参考数据。最后一节列出三项通用电路设计基准，供研究医学电子设备的读者参考。各表注明能取得的材料。部分竞赛已结束，仍可使用公开的训练数据和评分规则。

- [分子性质与药物设计](#drug)
- [医疗器械设计与验证](#device)
- [生理信号采集与监护](#signal)
- [模拟电路与印制电路板设计](#circuit)

<a id="drug"></a>

## 分子性质与药物设计

预测已有分子的性质、生成新的分子结构和判断对接姿势是否合理，是三种不同的评测。比较性质预测结果时，先核对测试集如何划分。按分子骨架划分，可以减少结构相近的分子同时进入训练集和测试集的情况。

| 研究 | 任务与比较方法 | 数据与程序 |
| --- | --- | --- |
| [MoleculeNet · Chemical Science 2018](https://doi.org/10.1039/C7SC02664A) · [摘要](https://pubmed.ncbi.nlm.nih.gov/29629118/) | 预测溶解度、毒性等性质。回归任务比较误差，分类任务需按子集选用 ROC-AUC 或 PR-AUC。 | [DeepChem 数据加载器](https://deepchem.readthedocs.io/en/latest/api_reference/moleculenet.html)列出各子集的划分和指标。 |
| [Therapeutics Data Commons · NeurIPS 2021](https://datasets-benchmarks-proceedings.neurips.cc/paper_files/paper/2021/hash/4c56ff4ce4aaf9573aa5dff913df997a-Abstract-round1.html) | ADMET 组按分子骨架划分数据，考查吸收、分布、代谢、排泄和毒性。对接组限制评分程序的调用次数。 | [ADMET](https://tdcommons.ai/benchmark/admet_group/overview/) 和 [Docking](https://tdcommons.ai/benchmark/docking_group/overview/) 分别提供任务、数据与评分规则。 |
| [GuacaMol · JCIM 2019](https://doi.org/10.1021/acs.jcim.8b00839) · [摘要](https://pubmed.ncbi.nlm.nih.gov/30887799/) | 分布学习任务比较生成分子集与参考分子集的结构和性质分布。目标导向任务考查能否满足预设条件。 | [评测程序与参考数据说明](https://github.com/BenevolentAI/guacamol) |
| [MOSES · Frontiers in Pharmacology 2020](https://doi.org/10.3389/fphar.2020.565644) | 结合有效性、唯一性、新颖性和内部多样性，检查生成结果是否集中在少数相似结构上。 | [数据划分和指标实现](https://github.com/molecularsets/moses) |
| [PoseBusters · Chemical Science 2024](https://doi.org/10.1039/D3SC04185A) · [摘要](https://pubmed.ncbi.nlm.nih.gov/38425520/) | 在对接位置偏差之外，检查键长、几何构型及原子间碰撞。可单独统计位置接近参考结构但未通过物理检查的样本。 | [检查工具与数据说明](https://github.com/maabuu/posebusters) |

<a id="device"></a>

## 医疗器械设计与验证

以膝关节生物力学为例，Open Knee(s) 提供建立模型所需的解剖结构与实验资料。若研究目的是检验模型预测的关节载荷是否准确，Knee Loads 挑战赛还有植入人工膝关节后传感器采集的载荷记录可供比较。

| 研究 | 设计问题与参照 | 数据与程序 |
| --- | --- | --- |
| [FDA 医疗器械流动模型 · ASAIO Journal 2017](https://doi.org/10.1097/MAT.0000000000000499) · [摘要](https://pubmed.ncbi.nlm.nih.gov/28114192/) | 用标准喷嘴和离心血泵比较不同团队的计算流体力学模拟。参照实验测得的流速、压力和溶血数据，检验计算误差。 | [多实验室测速研究](https://doi.org/10.1115/1.4003440)与[溶血实验](https://doi.org/10.1111/aor.12368)。原始数据的统一下载地址待核。 |
| [Open Knee(s) · Annals of Biomedical Engineering 2023](https://doi.org/10.1007/s10439-022-03074-0) | 膝关节有限元模型与同一标本的实验资料配套，可比较不同载荷下的运动和变形。 | [SimTK 模型库](https://simtk.org/projects/openknee)，下载条件见各文件说明。 |
| [Grand Challenge to Predict In Vivo Knee Loads · JOR 2012](https://doi.org/10.1002/jor.22023) · [摘要](https://pubmed.ncbi.nlm.nih.gov/22161745/) | 用步态、地面反作用力和肌电信号估算膝关节内外侧接触力，与植入式传感器的测量值比较。 | [历届竞赛数据和模型](https://simtk.org/projects/kneeloads) |
| [NinaPro · Scientific Data 2014](https://www.nature.com/articles/sdata201453) | 用表面肌电识别手部动作，研究肌电假手的控制方法。分别报告同一受试者多次重复动作的识别结果和跨受试者测试结果。 | [各子库和下载条件](https://ninapro.hevs.ch/)，受试者构成与传感器配置随子库而异。 |
| [MyoChallenge 2024 · NeurIPS 2025](https://neurips.cc/virtual/2025/poster/121866) | 上肢任务模拟人手与假肢传递物体，下肢任务模拟使用假肢在不同地形行走。 | [赛题与环境](https://sites.google.com/view/myosuite/myochallenge/myochallenge-2024) · [MyoSuite](https://github.com/MyoHub/myosuite) |
| [stEVE · Computers in Biology and Medicine 2025](https://doi.org/10.1016/j.compbiomed.2025.110844) · [摘要](https://pubmed.ncbi.nlm.nih.gov/40815997/) | 评估血管内介入机器人导航。比较导丝单独导航、主动脉弓解剖变异和双器械配合下的任务成功率。 | [模拟程序](https://github.com/lkarstensen/stEVE) · [三组基准环境](https://github.com/lkarstensen/stEVE_bench) |

<a id="signal"></a>

## 生理信号采集与监护

监护设备的采集质量、算法识别能力和报警表现需要分别验证。回放同一段记录可以比较两种算法，却无法测出两块采集板各自的输入噪声。

| 数据或竞赛 | 可比较的结果 | 获取方式 |
| --- | --- | --- |
| [MIT-BIH Noise Stress Test Database](https://physionet.org/content/nstdb/1.0.0/) | 基线漂移、肌电干扰及电极移动对心电检测的影响。比较不同信噪比下心搏检测的漏检率和误检率。 | PhysioNet 提供噪声记录和受干扰的心电记录，另见[原始心律失常库](https://physionet.org/content/mitdb/1.0.0/)。 |
| [PhysioNet/CinC 2011](https://physionet.org/content/challenge-2011/1.0.0/) | 判断移动采集的十二导联心电图是否需要重录。可分别统计误拒合格记录和接受不合格记录的比例。 | 竞赛页提供心电记录和质量判定规则。 |
| [PhysioNet/CinC 2015](https://physionet.org/content/challenge-2015/1.0.0/) | 结合心电、动脉压或光电容积脉搏波判断重症监护中的心律失常报警。评价减少误报的同时是否漏掉真实报警。 | 竞赛页提供多通道记录、评分说明及部分参赛代码。 |
| [BenchECG · npj Digital Medicine 2026](https://doi.org/10.1038/s41746-026-03196-y) | 在 8 个数据集、10 类任务上评估心电基础模型，比较不同信号及患者群体上的表现。 | [评测代码](https://github.com/dlaskalab/bench-xecg)，原始记录按各数据源的条件取得。 |

<a id="circuit"></a>

## 模拟电路与印制电路板设计

以下三项来自通用电子设计研究。以便携式心电仪为例，放大器、稳压器和电路板布局各有可借鉴的测试。整机的患者漏电流、电气隔离和电磁兼容性仍需另行验证。

| 基准 | 原研究考查的内容 | 与医学电子设计的关系 |
| --- | --- | --- |
| [AnalogGym · ICCAD 2024](https://doi.org/10.1145/3676536.3697117) | 30 种模拟电路拓扑，包括传感前端、放大器、基准电压源、低压差稳压器和锁相环。 | [电路及仿真脚本](https://github.com/CODA-Team/AnalogGym)中部分放大器和稳压器支持开源仿真工具。可在同一工艺条件下比较功耗、增益与带宽。 |
| [AICircuit · NeurIPS 2024 物理科学机器学习研讨会](https://github.com/AvestimehrResearchGroup/AICircuit) | 提供模拟与射频电路的参数和仿真结果，比较模型对电路性能的预测。 | 可用于研究可穿戴传感器的放大和无线通信电路。比较时注明电路拓扑和工艺条件。 |
| [PCB-Bench · ICLR 2026](https://iclr.cc/virtual/2026/poster/10009621) | 通过文字题、板图和完整工程资料考查元件布局、走线及设计规则的理解。 | [题目与评测程序](https://github.com/digailab/PCB-Bench)可用于考查读图能力。答题成绩无法说明实物电路板的抗干扰性能。 |

## 收录范围

2026 年 12 月 29 日补检。按分子生成、器械验证、假肢控制、监护信号及电子设计查阅 Europe PMC、NeurIPS、ICLR、PhysioNet 和 SimTK，核对原论文、竞赛页或维护者仓库。保留被后续研究用作对照的早期数据。模型库、原始信号和正式竞赛在表中分别说明，不计入临床目录的条目数。
