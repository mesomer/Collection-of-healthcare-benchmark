# Medical datasets and access conditions

[Clinical benchmarks](CATALOG.md) · [Download the clinical dataset index](../datasets.csv) · [Biomedical benchmarks and data](RELATED.md) · [Chinese edition](../DATASETS.md)

Follow the Data link in the clinical catalog to find the materials for a study. The tables below group datasets by access conditions. Select a dataset name for a download, application instructions or the paper’s data availability statement. The last column links to benchmarks that use the dataset.

The license governs modification, redistribution and commercial use. License labels come from dataset cards or author statements. A blank means the license has not been verified. Last checked on 29 December 2026.

- [Public](#public) (76) — The authors supply a public download or include the data in a repository.
- [Restricted](#restricted) (34) — Access may require registration, acceptance of terms or formal approval.
- [Platform](#platform) (1) — Researchers submit algorithms. The raw data stay on the evaluation platform.
- [Mixed](#mixed) (34) — The study uses materials with different access conditions.
- [Nonpublic](#nonpublic) (2) — The paper or project explicitly states that these materials are not distributed.
- [Unverified](#unverified) (5) — Access to the complete dataset has not been confirmed.

## Public

| Dataset or resource | License | Usage notes | Benchmarks |
| --- | --- | --- | --- |
| <a id="d004"></a>[CMB](https://huggingface.co/datasets/FreedomIntelligence/CMB) | apache-2.0 | Exam questions and clinical cases are stored separately. | [CMB](CATALOG.md#b-d004) |
| <a id="d007"></a>[JMedBench](https://huggingface.co/datasets/Coldog2333/JMedBench) |  | Japanese tasks are organized by subdirectory. | [JMedBench](CATALOG.md#b-d007) |
| <a id="d008"></a>[MedQA](https://drive.google.com/file/d/1ImYUSLk9JbgHXOemfvyiDiirluZHPeQw/view) |  | The authors provide archives of exam questions and textbooks. | [MedQA](CATALOG.md#b-d008), [Medmarks](CATALOG.md#b-d002), [MIRAGE](CATALOG.md#b-d015), [CRAFT-MD](CATALOG.md#b-d040), [AgentClinic](CATALOG.md#b-d042), [MultiMedQA](CATALOG.md#b-d101), [MetaMedQA](CATALOG.md#b-d110) |
| <a id="d009"></a>[MedMCQA](https://github.com/MedMCQA/MedMCQA) |  | Distinguish training, validation and test splits and check which have answer keys. | [MedMCQA](CATALOG.md#b-d009), [Medmarks](CATALOG.md#b-d002), [MIRAGE](CATALOG.md#b-d015), [MultiMedQA](CATALOG.md#b-d101) |
| <a id="d010"></a>[MMedBench](https://huggingface.co/datasets/Henrychur/MMedBench) | cc-by-nc-4.0 | Questions in six languages for noncommercial use only. | [MMedBench](CATALOG.md#b-d010) |
| <a id="d012"></a>[MedXpertQA](https://huggingface.co/datasets/TsinghuaC3I/MedXpertQA) | mit | Text-only and multimodal questions are available in separate groups. | [MedXpertQA](CATALOG.md#b-d012), [Medmarks](CATALOG.md#b-d002) |
| <a id="d013"></a>[TCM-Ladder](https://huggingface.co/datasets/timzzyus/TCM-Ladder) | cc-by-4.0 | Traditional Chinese medicine questions with text, images and video. | [TCM-Ladder](CATALOG.md#b-d013) |
| <a id="d014"></a>[PubMedQA](https://github.com/pubmedqa/pubmedqa) |  | Manually labeled, unlabeled and automatically generated examples are stored separately. | [PubMedQA](CATALOG.md#b-d014), [Medmarks](CATALOG.md#b-d002), [MIRAGE](CATALOG.md#b-d015), [MedHallu](CATALOG.md#b-d093), [MultiMedQA](CATALOG.md#b-d101) |
| <a id="d015"></a>[MIRAGE](https://github.com/Teddy-XiongGZ/MIRAGE) |  | Questions are in `benchmark.json`. Prepare the retrieval corpora separately. | [MIRAGE](CATALOG.md#b-d015) |
| <a id="d022"></a>[MedOdyssey](https://github.com/JOHNNY-fans/MedOdyssey/tree/main/dataset) |  | See the repository's `dataset` directory for each long-context task. | [MedOdyssey](CATALOG.md#b-d022) |
| <a id="d026"></a>[MedCalc-Bench](https://github.com/ncbi-nlp/MedCalc-Bench) |  | The repository hosts the original training and test files. A revised Verified edition is also available. | [MedCalc-Bench](CATALOG.md#b-d026), [Medmarks](CATALOG.md#b-d002) |
| <a id="d027"></a>[DiagnosisArena](https://huggingface.co/datasets/SII-SPIRAL-MED/DiagnosisArena) |  | Questions draw on published cases. Check the journal's license before reproducing a case. | [DiagnosisArena](CATALOG.md#b-d027) |
| <a id="d028"></a>[LiveClin](https://huggingface.co/datasets/AQ-MedAI/LiveClin) | cc-by-nc-sa-4.0 | Cases and questions change across releases. Record the version used. | [LiveClin](CATALOG.md#b-d028) |
| <a id="d031"></a>[LLMEval-Med](https://huggingface.co/datasets/llmeval-fdu/LLMEval-Med) |  | Clinical QA reviewed by physicians. | [LLMEval-Med](CATALOG.md#b-d031) |
| <a id="d035"></a>[DDx-TRACE](https://huggingface.co/datasets/Anonym001/DDx-TRACE) | cc-by-nc-sa-4.0 | Neuroimaging cases and differential diagnosis tasks. | [DDx-TRACE](CATALOG.md#b-d035) |
| <a id="d036"></a>[WARD](https://github.com/Dingsuper-creator/WARD/tree/main/data) |  | Use matching versions of the cases, reference answers and interactive environment. | [WARD](CATALOG.md#b-d036) |
| <a id="d039"></a>[MedQA-CS-Student](https://huggingface.co/datasets/bio-nlp-umass/MedQA-CS-Student) | cc-by-nc-4.0 | This link covers the medical student task. See the project documentation for the examiner task. | [MedQA-CS](CATALOG.md#b-d039) |
| <a id="d041"></a>[MediQ](https://huggingface.co/datasets/stellalisy/mediQ) |  | Questions and histories for simulated consultations. | [MediQ](CATALOG.md#b-d041) |
| <a id="d043"></a>[MVME](https://github.com/LibertFan/AI_Hospital) |  | See `src/data/patients.json` for the MVME cases. | [AI Hospital](CATALOG.md#b-d043) |
| <a id="d044"></a>[3MDBench](https://huggingface.co/datasets/univanxx/3mdbench) |  | Telemedicine cases with images and text. | [3MDBench](CATALOG.md#b-d044) |
| <a id="d047"></a>[HealthBench](https://github.com/openai/simple-evals/blob/main/healthbench_eval.py) |  | The scoring script points to three JSONL files via `INPUT_PATH`, `INPUT_PATH_HARD` and `INPUT_PATH_CONSENSUS`. | [HealthBench](CATALOG.md#b-d047), [Medmarks](CATALOG.md#b-d002) |
| <a id="d048"></a>[LiveQA Medical](https://github.com/abachaa/LiveQA_MedicalTask_TREC2017) |  | Files for the TREC 2017 medical advice task. | [LiveQA Medical](CATALOG.md#b-d048), [MultiMedQA](CATALOG.md#b-d101) |
| <a id="d049"></a>[MedicationQA](https://github.com/abachaa/Medication_QA_MedInfo2019) | cc-by-4.0 | Consumer medication questions and reference answers. | [MedicationQA](CATALOG.md#b-d049), [MultiMedQA](CATALOG.md#b-d101) |
| <a id="d050"></a>[HELPMed](https://huggingface.co/datasets/ambean/HELPMed) | mit | Ten medical scenarios and materials from the human–AI trial. | [HELPMed](CATALOG.md#b-d050) |
| <a id="d052"></a>[CounselBench-Eval](https://huggingface.co/datasets/izi-ano/CounselBench-Eval) | cc-by-nc-nd-4.0 | The link points to CounselBench-Eval, which includes expert assessments. | [CounselBench](CATALOG.md#b-d052) |
| <a id="d054"></a>[MedAgentBench](https://github.com/stanfordmlgroup/MedAgentBench) |  | Tasks and a FHIR environment preloaded with simulated records. Obtain reference programs separately. | [MedAgentBench](CATALOG.md#b-d054) |
| <a id="d055"></a>[MedAgentBench v2](https://github.com/ericoericochen/medagentbenchv2) |  | See `test_data_v2.json` for the new multistep tasks. | [MedAgentBench v2](CATALOG.md#b-d055) |
| <a id="d057"></a>[MedicalAgentsBench](https://huggingface.co/datasets/super-dainiu/MedicalAgentsBench) | mit | The released subset of difficult questions retains the original question bank names. | [MedicalAgentsBench](CATALOG.md#b-d057) |
| <a id="d058"></a>[MedMemoryBench](https://huggingface.co/datasets/Cyan27/MedMemoryBench) | cc-by-nc-sa-4.0 | Synthetic longitudinal conversations and memory probes. | [MedMemoryBench](CATALOG.md#b-d058) |
| <a id="d059"></a>[MedEvoEval](https://www.kaggle.com/datasets/anonymousmedevoeval/medevoeval-anonymous-review-dataset) | cc-by-nc-sa-4.0 | 700 simulated cases with records of the corresponding care processes. | [MedEvoEval](CATALOG.md#b-d059) |
| <a id="d062"></a>[TrialAgentBench](https://huggingface.co/datasets/BradSegal/TrialAgentBench) | cc-by-4.0 | Simulated clinical trial records and analysis tasks. | [TrialAgentBench](CATALOG.md#b-d062) |
| <a id="d064"></a>[χ-Bench](https://huggingface.co/datasets/actava/chi-bench) | apache-2.0 | Tasks and policy documents for simulated health insurance workflows. | [χ-Bench](CATALOG.md#b-d064) |
| <a id="d068"></a>[ChestAgentBench](https://huggingface.co/datasets/wanglab/chest-agent-bench) |  | Chest radiograph QA files. Prepare the images following the source project's instructions. | [ChestAgentBench](CATALOG.md#b-d068) |
| <a id="d070"></a>[VQA-RAD](https://osf.io/89kps/) |  | OSF hosts the radiology images and clinical QA pairs. | [VQA-RAD](CATALOG.md#b-d070) |
| <a id="d071"></a>[SLAKE](https://huggingface.co/datasets/BoKelvin/SLAKE) | cc-by-4.0 | Questions in Chinese and English, images and region annotations. | [SLAKE](CATALOG.md#b-d071) |
| <a id="d072"></a>[ROCOv2](https://doi.org/10.1038/s41597-024-03496-6) |  | The paper's Data Records section lists Zenodo deposits. Check the version before downloading. | [ROCOv2](CATALOG.md#b-d072) |
| <a id="d074"></a>[MedVidQA](https://osf.io/pc594/) |  | Select annotations by challenge year. Video availability depends on the source platform. | [MedVidQA](CATALOG.md#b-d074) |
| <a id="d077"></a>[MMOral-OPG-Bench](https://huggingface.co/datasets/OralGPT/MMOral-OPG-Bench) | mit | The dataset page uses the name MMOral-OPG-Bench. | [MMOral-Bench](CATALOG.md#b-d077) |
| <a id="d078"></a>[U2-BENCH](https://huggingface.co/datasets/DolphinAI/u2-bench) | cc-by-nc-nd-4.0 | Ultrasound cases organized by task. Noncommercial use only. Redistribution of adaptations is prohibited. | [U2-BENCH](CATALOG.md#b-d078) |
| <a id="d079"></a>[Fetal-Gauge](https://github.com/BioMedIA-MBZUAI/FETAL-GAUGE) |  | Fetal ultrasound images and QA pairs. | [Fetal-Gauge](CATALOG.md#b-d079) |
| <a id="d080"></a>[EndoBench](https://huggingface.co/datasets/Saint-lsy/EndoBench) | cc-by-sa-3.0 | The original EndoBench. An extended version is also available. | [EndoBench](CATALOG.md#b-d080) |
| <a id="d081"></a>[EndoSCOP-V](https://huggingface.co/datasets/Abhi25t/EndoSCOP-V) | cc-by-nc-sa-4.0 | Videos and accompanying questions and answers. A mirror is available on Harvard Dataverse. | [EndoSCOP-V](CATALOG.md#b-d081) |
| <a id="d083"></a>[SORBE](https://github.com/UniverseOfUniverse/SORBE/tree/main/data) |  | The `data` directory contains 3,215 QA pairs and 9,769 images. | [SORBE](CATALOG.md#b-d083) |
| <a id="d086"></a>[MedSG-Bench](https://huggingface.co/MedSG-Bench) |  | The project releases data by task. Source licenses also apply to the original images. | [MedSG-Bench](CATALOG.md#b-d086) |
| <a id="d087"></a>[M3CoTBench](https://huggingface.co/datasets/APRIL-AIGC/M3CoTBench) | mit | Imaging reasoning questions organized by examination type. | [M3CoTBench](CATALOG.md#b-d087) |
| <a id="d090"></a>[MedMosaic](https://huggingface.co/datasets/CentificResearchLab/MedMosaic) | cc-by-4.0 | Medical audio and accompanying QA pairs. | [MedMosaic](CATALOG.md#b-d090) |
| <a id="d091"></a>[HEARTS](https://huggingface.co/datasets/yang-ai-lab/HEARTS) |  | Health time-series reasoning tasks. Check copyright terms for each original source. | [HEARTS](CATALOG.md#b-d091) |
| <a id="d093"></a>[MedHallu](https://huggingface.co/datasets/UTAustin-AIHealth/MedHallu) |  | Fact-checking tasks derived from PubMedQA. | [MedHallu](CATALOG.md#b-d093), [Medmarks](CATALOG.md#b-d002) |
| <a id="d094"></a>[DAS](https://huggingface.co/datasets/JZPeterPan/DAS-Mediacal-Red-Teaming-Data) | mit | The authors' data for dynamic safety evaluation. | [DAS](CATALOG.md#b-d094) |
| <a id="d095"></a>[MedSafety-Eval](https://github.com/AI4LIFE-GROUP/med-safety-bench) |  | The MedSafety-Eval test set is for research only. | [MedSafetyBench](CATALOG.md#b-d095) |
| <a id="d097"></a>[CLINIC](https://huggingface.co/datasets/Agcs12/CLINIC) |  | Multilingual safety and fairness questions. | [CLINIC](CATALOG.md#b-d097) |
| <a id="d098"></a>[MedMisBench](https://huggingface.co/datasets/HongjianZhou/MedMisBench) |  | Medical questions with misleading context. | [MedMisBench](CATALOG.md#b-d098) |
| <a id="d099"></a>[Cancer-Myth](https://huggingface.co/datasets/Cancer-Myth/Cancer-Myth) | cc-by-4.0 | Cancer questions annotated for false premises. | [Cancer-Myth](CATALOG.md#b-d099) |
| <a id="ptb"></a>[PTB-XL](https://physionet.org/content/ptb-xl/) |  | Twelve-lead ECGs. | [ECG-Reasoning-Benchmark](CATALOG.md#b-d089), [Multimodal AMIE](CATALOG.md#b-d140) |
| <a id="d102"></a>[MedS-Bench](https://huggingface.co/datasets/Henrychur/MedS-Bench) |  | This link points to the evaluation set. MedS-Ins is the companion training set. | [MedS-Bench](CATALOG.md#b-d102) |
| <a id="d103"></a>[ScholarQA-Bio](https://github.com/AkariAsai/ScholarQABench/tree/main/data/scholarqa_bio) |  | Use the `scholarqa_bio` subdirectory of ScholarQABench. | [ScholarQA-Bio](CATALOG.md#b-d103) |
| <a id="d104"></a>[MedQARo](https://github.com/ana-rogoz/MedQARo) | cc-by-nc-sa-4.0 | The repository's Dataset section links to an external download. | [MedQARo](CATALOG.md#b-d104) |
| <a id="d106"></a>[AMEGA](https://github.com/DATEXIS/AMEGA-benchmark) |  | The repository lists 24 scenarios and 163 questions. Specify the version used. The authors ask users to avoid republishing questions. | [AMEGA](CATALOG.md#b-d106) |
| <a id="d107"></a>[PH-LLM cases](https://github.com/google-health/consumer-health-research/tree/main/phllm/data) |  | The 857 cases include training and evaluation material. The authors also provide model answers for 100 held-out cases. | [PH-LLM sleep and fitness cases](CATALOG.md#b-d107) |
| <a id="d109"></a>[SonoInstruct / SonoBench](https://huggingface.co/datasets/Ssdaizi/SonoInstruct) | apache-2.0 | SonoBench test files are in SonoInstruct's `parquet_full_test` directory. | [SonoBench](CATALOG.md#b-d109) |
| <a id="d110"></a>[MetaMedQA](https://huggingface.co/datasets/maximegmd/MetaMedQA) | cc-by-4.0 | The data page provides the test set. The paper also lists adapted MedQA-USMLE questions. | [MetaMedQA](CATALOG.md#b-d110) |
| <a id="d111"></a>[HealthAdvice](https://github.com/rachellea/LLMPatientSafety/tree/main/SupplementaryDocuments) |  | See `SupplementaryDocuments` for questions, responses and physician rating forms. | [HealthAdvice](CATALOG.md#b-d111) |
| <a id="d112"></a>[HealthContradict](https://github.com/tinaboya/HealthContradict) |  | The repository includes questions, evidence, queries and evaluation software. | [HealthContradict](CATALOG.md#b-d112) |
| <a id="d114"></a>[AfriSpeech-Dialog](https://github.com/intron-innovation/AfriSpeech-Dialog) |  | See `data` for sample recordings and metadata. Filter by conversation type for medical dialogue. | [AfriSpeech-Dialog](CATALOG.md#b-d114) |
| <a id="d115"></a>[RoBBR](https://huggingface.co/datasets/RoBBR-Benchmark/RoBBR) | cc-by-nc-4.0 | The data page lists study reports and bias assessment tasks. | [RoBBR](CATALOG.md#b-d115) |
| <a id="d116"></a>[CMedCalc-Bench](https://github.com/Zhihong-Zhu/CMedCalc-Bench) |  | The repository provides questions and tools to evaluate intermediate steps. | [CMedCalc-Bench](CATALOG.md#b-d116) |
| <a id="d121"></a>[CMedTEB](https://huggingface.co/datasets/PhilipGAQ/CMedTEB) | cc-by-nc-sa-4.0 | The CARE project's benchmark for Chinese medical text embeddings. | [CMedTEB](CATALOG.md#b-d121) |
| <a id="d123"></a>[MedEinst](https://huggingface.co/datasets/zhui711/MedEinst) | cc-by-4.0 | Keep the original and revised cases paired. | [MedEinst](CATALOG.md#b-d123) |
| <a id="d124"></a>[MedErrBench](https://github.com/congboma/MedErrBench) |  | Separate training, validation and test files for each language. | [MedErrBench](CATALOG.md#b-d124) |
| <a id="d125"></a>[ClinHallu](https://huggingface.co/datasets/Alibaba-DAMO-Academy/ClinHallu) |  | The project includes scripts and prompt templates for assessment at each stage. | [ClinHallu](CATALOG.md#b-d125) |
| <a id="d127"></a>[MedSNIP-Bench](https://huggingface.co/datasets/MBZUAI/MedSNIP) | cc-by-4.0 | The data page is called MedSNIP. The evaluation subset is MedSNIP-Bench. | [MedSNIP-Bench](CATALOG.md#b-d127) |
| <a id="d130"></a>[MedCUA-Bench](https://github.com/Jia7878/MedCUA-BenchMark) |  | The project supplies scenarios and setup instructions for OpenEMR and OHIF. | [MedCUA-Bench](CATALOG.md#b-d130) |
| <a id="d131"></a>[MedMT-Bench](https://github.com/hiyyc/MedMT-Bench) |  | See the `datas` directory for test conversations. | [MedMT-Bench](CATALOG.md#b-d131) |
| <a id="d135"></a>[TrialDesignBench](https://github.com/hanktang-research/TrialDesignBench) | cc-by-4.0 | Version 2 provides trial fields and expert reference designs. See the `v1.0` tag for the first release. | [TrialDesignBench](CATALOG.md#b-d135) |
| <a id="d137"></a>[DiagRare-Bench](https://huggingface.co/datasets/Dharini24/DiagRare_Bench) | apache-2.0 | The project includes cases and software for analyzing diagnostic rankings. | [DiagRare-Bench](CATALOG.md#b-d137) |
| <a id="scin"></a>[SCIN](https://github.com/google-research-datasets/scin) | SCIN Data Use License | Volunteer-contributed skin photographs and histories with dermatologist annotations. | [Multimodal AMIE](CATALOG.md#b-d140) |

## Restricted

| Dataset or resource | License | Usage notes | Benchmarks |
| --- | --- | --- | --- |
| <a id="d011"></a>[AfriMed-QA](https://huggingface.co/datasets/intronhealth/afrimedqa_v2) | cc-by-sa-4.0 | Sign in to Hugging Face and accept the data terms. | [AfriMed-QA](CATALOG.md#b-d011) |
| <a id="d019"></a>[BRIDGE-Open](https://huggingface.co/datasets/YLab-Open/BRIDGE-Open) |  | The link covers BRIDGE-Open only. Sign in and request access. | [BRIDGE](CATALOG.md#b-d019) |
| <a id="d021"></a>[CBLUE](https://tianchi.aliyun.com/dataset/dataDetail?dataId=95414) |  | The Tianchi platform hosts these Chinese medical language understanding tasks. | [CBLUE](CATALOG.md#b-d021) |
| <a id="d023"></a>[EHRNote-ChatQA](https://github.com/ji-youn-kim/EHRNote-ChatQA) |  | Source notes require MIMIC-IV-Note authorization. The repository says the QA pairs will appear separately on PhysioNet. | [EHRNote-ChatQA](CATALOG.md#b-d023) |
| <a id="d025"></a>[M4Bench](https://github.com/hannesill/m4) |  | Task descriptions are available. Reconstructing clinical variables requires access to MIMIC-IV and eICU. | [M4Bench](CATALOG.md#b-d025) |
| <a id="d029"></a>[GPBench](https://github.com/AIPrimaryCare) |  | Noncommercial research requires a signed agreement. Only the development set includes the full rubric. | [GPBench](CATALOG.md#b-d029) |
| <a id="d030"></a>[ClinicalBench](https://github.com/canyuchen/ClinicalBench) |  | Apply separately for MIMIC-III and MIMIC-IV. | [ClinicalBench](CATALOG.md#b-d030) |
| <a id="d032"></a>[MIMIC-CDM](https://physionet.org/content/mimic-iv-ext-cdm/) |  | PhysioNet hosts these cases derived from MIMIC-IV. | [MIMIC-CDM](CATALOG.md#b-d032) |
| <a id="d033"></a>[LongMedBench](https://github.com/C-1995-O1-HALE-POPP/LongMedBench) |  | The repository explains reconstruction. Request records and clinical notes separately. | [LongMedBench](CATALOG.md#b-d033) |
| <a id="d037"></a>[ClinTRACE VMR](https://fairhealth.github.io/clintrace/dataset.html) |  | The authors mark access as restricted. The project page provides neither the 1,464 case files nor an application procedure. | [ClinTRACE](CATALOG.md#b-d037) |
| <a id="d038"></a>[CHAMPS](https://github.com/uw-codaproject/champs-cod-benchmark) |  | Request surveillance data from CHAMPS. The repository contains analysis code only. | [CHAMPS cause of death](CATALOG.md#b-d038) |
| <a id="d046"></a>[PsyHospital](https://github.com/Nomothings/PsyHospital) |  | Derived cases are for research only and subject to the partner project's data use agreement. | [PsyHospital](CATALOG.md#b-d046) |
| <a id="d051"></a>[DischargeSim](https://github.com/michaels6060/DischargeSim) |  | The simulation uses MIMIC-IV records. Generated conversations and source records are managed separately. | [DischargeSim](CATALOG.md#b-d051) |
| <a id="d063"></a>[PhysicianBench FHIR records](https://stanford.redivis.com/datasets/a0ek-0ad8tjsw9) |  | Stanford Redivis distributes the record environment under its access terms. | [PhysicianBench](CATALOG.md#b-d063) |
| <a id="d066"></a>[GMAI-MMBench](https://huggingface.co/datasets/myuniverse/GMAI-MMBench) | apache-2.0 | Sign in to Hugging Face and accept the access terms. | [GMAI-MMBench](CATALOG.md#b-d066) |
| <a id="d069"></a>[DrVD-Bench](https://huggingface.co/datasets/jerry1565/DrVD-Bench) | apache-2.0 | Sign in to Hugging Face and accept the access terms. | [DrVD-Bench](CATALOG.md#b-d069) |
| <a id="d073"></a>[ReXVal](https://physionet.org/content/rexval-dataset/1.0.0/) |  | PhysioNet requires research credentials and a data use agreement. | [ReXVal](CATALOG.md#b-d073) |
| <a id="d075"></a>[CXReasonBench](https://physionet.org/content/chexstruct-cxreasonbench/) |  | PhysioNet hosts CheXStruct and CXReasonBench. The original images come from MIMIC-CXR. | [CXReasonBench](CATALOG.md#b-d075) |
| <a id="d076"></a>[CXR-QBA](https://physionet.org/content/mimic-ext-cxr-qba/1.0.0/) |  | PhysioNet's terms govern QA pairs, localization labels and original chest radiographs. | [CXR-QBA](CATALOG.md#b-d076) |
| <a id="d084"></a>[MedLesionVQA](https://github.com/bytedance/MedLesionVQA) |  | Request validation and test sets by email as directed in the README. | [MedLesionVQA](CATALOG.md#b-d084) |
| <a id="mimic3"></a>[MIMIC-III](https://physionet.org/content/mimiciii/1.4/) |  | ICU records. Credentialing required. | [ClinicalBench](CATALOG.md#b-d030), [MedAgentGym](CATALOG.md#b-d053) |
| <a id="mimic4"></a>[MIMIC-IV](https://physionet.org/content/mimiciv/) |  | Structured inpatient and ICU records. Check the version when reproducing results. | [CLUE (clinical)](CATALOG.md#b-d018), [M4Bench](CATALOG.md#b-d025), [ClinicalBench](CATALOG.md#b-d030), [MIMIC-CDM](CATALOG.md#b-d032), [LongMedBench](CATALOG.md#b-d033), [AgentClinic](CATALOG.md#b-d042), [DischargeSim](CATALOG.md#b-d051), [MedAgentBoard](CATALOG.md#b-d056), [MedUIGym](CATALOG.md#b-d061), [LLM Benchmark for Clinical-Decision Support](CATALOG.md#b-d105), [PhysAssistBench](CATALOG.md#b-d132), [MedMCP-Calc](CATALOG.md#b-d119), [MediEval](CATALOG.md#b-d120) |
| <a id="notes"></a>[MIMIC-IV-Note](https://physionet.org/content/mimic-iv-note/) |  | Discharge summaries and radiology reports released separately from structured records. | [CLUE (clinical)](CATALOG.md#b-d018), [EHRNote-ChatQA](CATALOG.md#b-d023), [LongMedBench](CATALOG.md#b-d033), [LLM Benchmark for Clinical-Decision Support](CATALOG.md#b-d105), [MedCPEnv](CATALOG.md#b-d133) |
| <a id="cxr"></a>[MIMIC-CXR](https://physionet.org/content/mimic-cxr/) |  | Original chest radiographs and reports. | [MedHEB](CATALOG.md#b-d017), [CXR-QBA](CATALOG.md#b-d076), [MedMAP](CATALOG.md#b-d138) |
| <a id="jpg"></a>[MIMIC-CXR-JPG](https://physionet.org/content/mimic-cxr-jpg/) |  | JPEG chest radiographs and structured labels. | [CXReasonBench](CATALOG.md#b-d075), [CARES (vision)](CATALOG.md#b-d096), [MedMAP](CATALOG.md#b-d138) |
| <a id="eicu"></a>[eICU-CRD](https://physionet.org/content/eicu-crd/) |  | Multicenter ICU database. | [M4Bench](CATALOG.md#b-d025), [MedAgentGym](CATALOG.md#b-d053) |
| <a id="ecg"></a>[MIMIC-IV-ECG](https://physionet.org/content/mimic-iv-ecg/1.0/) |  | Diagnostic ECG waveforms. | [ECG-Reasoning-Benchmark](CATALOG.md#b-d089) |
| <a id="d105"></a>[LLM Benchmark for Clinical-Decision Support](https://github.com/BIMSBbioinfo/medLLMbenchmark) |  | Follow the repository instructions to reconstruct cases from MIMIC-IV, emergency department records and clinical notes. | [LLM Benchmark for Clinical-Decision Support](CATALOG.md#b-d105) |
| <a id="d108"></a>[Merlin abdominal CT and reports](https://stanfordaimi.azurewebsites.net/datasets/60b9c7ff-877b-48ce-96c3-0194c8205c40) |  | Available through Stanford AIMI. The full set of paired studies differs in size from the pretraining subset. | [Merlin abdominal CT](CATALOG.md#b-d108) |
| <a id="d117"></a>[MedFact](https://www.codabench.org/competitions/16786/) |  | Register on Codabench to download the competition edition. The 2026 competition has ended. | [MedFact](CATALOG.md#b-d117) |
| <a id="d120"></a>[MediEval](https://github.com/ZhanQu945/MediEval) |  | Prepare the MIMIC-IV and UMLS files following the repository instructions. | [MediEval](CATALOG.md#b-d120) |
| <a id="d128"></a>[GPAgentBench-2K](https://huggingface.co/datasets/Frank-xd/GPAgentBench-2K) | cc-by-nc-4.0 | Sign in and accept the terms. The training set contains 1,943 cases and the test set 485. | [GPAgentBench-2K](CATALOG.md#b-d128) |
| <a id="d132"></a>[PhysAssistBench](https://github.com/HINTLab/PhysAssistBench) |  | Evaluation conversations derived from MIMIC-IV require PhysioNet credentials. | [PhysAssistBench](CATALOG.md#b-d132) |
| <a id="ed"></a>[MIMIC-IV-ED](https://physionet.org/content/mimic-iv-ed/2.2/) |  | Emergency department visits and triage records. Link these to clinical notes and inpatient records. | [LLM Benchmark for Clinical-Decision Support](CATALOG.md#b-d105) |

## Platform

| Dataset or resource | License | Usage notes | Benchmarks |
| --- | --- | --- | --- |
| <a id="d020"></a>[DRAGON](https://doi.org/10.1038/s41746-025-01626-x) |  | Reports from five Dutch hospitals stay on the platform, where submitted algorithms can process them. | [DRAGON](CATALOG.md#b-d020) |

## Mixed

| Dataset or resource | License | Usage notes | Benchmarks |
| --- | --- | --- | --- |
| <a id="d001"></a>[MedHELM dataset list](https://doi.org/10.1038/s41591-025-04151-2) |  | 16 public datasets, seven available on request and 14 nonpublic datasets. | [MedHELM](CATALOG.md#b-d001) |
| <a id="d002"></a>[Medmarks](https://github.com/MedARC-AI/medmarks) |  | See the repository's Datasets table for each subset's license. | [Medmarks](CATALOG.md#b-d002) |
| <a id="d003"></a>[MedBench (Liu et al.)](https://medbench.opencompass.org.cn/) |  | Combines public and in-house questions. The platform version can change. | [MedBench (Liu et al.)](CATALOG.md#b-d003) |
| <a id="d006"></a>[MultiMedEval subsets](https://github.com/corentin-ryr/MultiMedEval) |  | The toolkit loads each source separately. Some datasets, including SLAKE, require separate preparation. | [MultiMedEval](CATALOG.md#b-d006) |
| <a id="d016"></a>[M3Retrieve](https://huggingface.co/collections/ArkaAcharya/m3retrieve-benchmarking-multimodal-retrieval-for-medicine-68f67e43f0bf271334690d07) |  | The authors compiled these retrieval subsets. Consult the original data cards. | [M3Retrieve](CATALOG.md#b-d016) |
| <a id="d017"></a>[MedHEB](https://github.com/ziz-797/MedHEB/tree/main/data) |  | Download each imaging dataset as directed. Apply separately for MIMIC-CXR. | [MedHEB](CATALOG.md#b-d017) |
| <a id="d018"></a>[CLUE (clinical)](https://github.com/TIO-IKIM/CLUE) |  | Clinical coding and discharge summary tasks require MIMIC access. | [CLUE (clinical)](CATALOG.md#b-d018) |
| <a id="d024"></a>[EHR-ChatQA](https://github.com/glee4810/EHR-ChatQA) |  | The project links to SQLite databases. Check the MIMIC and eICU terms before use. | [EHR-ChatQA](CATALOG.md#b-d024) |
| <a id="d034"></a>[MTBBench](https://github.com/bunnelab/MTBBench) |  | Obtain each source, including HANCOCK and cBioPortal, as directed by the project. | [MTBBench](CATALOG.md#b-d034) |
| <a id="d040"></a>[CRAFT-MD](https://github.com/rajpurkarlab/craft-md) |  | Cases are in the `data` directory. Obtain NEJM images from the original links. | [CRAFT-MD](CATALOG.md#b-d040) |
| <a id="d042"></a>[AgentClinic](https://github.com/SamuelSchmidgall/AgentClinic) |  | Cases come from MedQA, NEJM and MIMIC-IV. MIMIC-IV requires authorization. | [AgentClinic](CATALOG.md#b-d042) |
| <a id="d053"></a>[MedAgentGym](https://github.com/wshi83/MedAgentGym) |  | The public release omits some EHR tasks. Sources such as MIMIC-III require separate applications. | [MedAgentGym](CATALOG.md#b-d053) |
| <a id="d056"></a>[MedAgentBoard](https://github.com/yhzhu99/MedAgentBoard) |  | Prepare each subtask separately. Components using MIMIC-IV require authorization. | [MedAgentBoard](CATALOG.md#b-d056) |
| <a id="d061"></a>[MedUIGym](https://www.modelscope.cn/datasets/qiaoyitong/MedUIGym) |  | ModelScope hosts some tasks. Prepare EHR tasks under the original data agreements. | [MedUIGym](CATALOG.md#b-d061) |
| <a id="d065"></a>[MedFlowBench](https://github.com/JakobShen/Med_Flow_Bench) |  | The software omits some images. Download radiology studies and pathology slides separately as directed. | [MedFlowBench](CATALOG.md#b-d065) |
| <a id="d067"></a>[OmniMedVQA](https://huggingface.co/datasets/foreverbeliever/OmniMedVQA) |  | Only part of the collection is public. Obtain the original images for the `Restricted-access` directory separately. | [OmniMedVQA](CATALOG.md#b-d067) |
| <a id="d082"></a>[PathView-Bench](https://github.com/JoeyFe/PathView-Bench) |  | The project provides preparation tools. Obtain pathology images from each original source. | [PathView-Bench](CATALOG.md#b-d082) |
| <a id="d085"></a>[FOCUS](https://github.com/dsrestrepo/FOCUS-Retinal-Benchmark) |  | Obtain the ten fundus datasets separately. Some require PhysioNet authorization. | [FOCUS](CATALOG.md#b-d085) |
| <a id="d088"></a>[MedTEC-Bench](https://github.com/machine-intelligence-lab-wvu/MedTEC-Bench/tree/main/data) |  | The project supplies evaluation materials. Obtain source images according to each provider's instructions. | [MedTEC-Bench](CATALOG.md#b-d088) |
| <a id="d089"></a>[ECG-Reasoning-Benchmark](https://huggingface.co/datasets/Jwoo5/ECG-Reasoning-Benchmark) | odbl | Questions and measurements are available. Raw waveforms come from PTB-XL and MIMIC-IV-ECG. | [ECG-Reasoning-Benchmark](CATALOG.md#b-d089) |
| <a id="d092"></a>[MEDEC](https://github.com/abachaa/MEDEC#data-access) |  | MEDEC-MS is public. MEDEC-UW validation and test sets require approval. | [MEDEC](CATALOG.md#b-d092), [Medmarks](CATALOG.md#b-d002) |
| <a id="d096"></a>[CARES (vision)](https://github.com/richard-peng-xia/CARES/tree/main/data) |  | Questions and images are separate. MIMIC-CXR-JPG requires authorization. | [CARES (vision)](CATALOG.md#b-d096) |
| <a id="d101"></a>[MultiMedQA / HealthSearchQA](https://www.nature.com/articles/s41586-023-06291-2) |  | See the original Nature paper's supplement for HealthSearchQA. Obtain the other six collections from their sources. | [MultiMedQA](CATALOG.md#b-d101) |
| <a id="d113"></a>[ChallengeClinicalQA](https://github.com/HanjieChen/ChallengeClinicalQA) |  | The repository links to Medbullets and JAMA cases. Consult the original journal for the latter. | [ChallengeClinicalQA](CATALOG.md#b-d113) |
| <a id="d118"></a>[Asclepius](https://github.com/ljwztc/Asclepius) |  | The development set includes 100 questions with answers. Organizers retain the test answers. | [Asclepius](CATALOG.md#b-d118) |
| <a id="d119"></a>[MedMCP-Calc](https://github.com/SPIRAL-MED/MedMCP-Calc) |  | Evaluation requires PostgreSQL. Simulated records draw on MIMIC-IV and synthetic data. | [MedMCP-Calc](CATALOG.md#b-d119) |
| <a id="d122"></a>[MedMultiBench](https://github.com/pkusixspace/MedMultiBench) |  | Materials are organized by task. Images come from several public datasets. | [MedMultiBench](CATALOG.md#b-d122) |
| <a id="d126"></a>[MMedAgentBench](https://github.com/ZhangXiangyi0523/MMedAgentBench) |  | The authors have released examples only. The full cases await ethics review. | [MMedAgentBench](CATALOG.md#b-d126) |
| <a id="d133"></a>[MedCPEnv](https://huggingface.co/datasets/skylenage/MedCPEnv-Dataset) | mit | The authors provide simulated cases and a fee schedule. Original discharge summaries come from MIMIC-IV-Note. | [MedCPEnv](CATALOG.md#b-d133) |
| <a id="d134"></a>[Auto-MD-bench](https://github.com/Edwin0080/Auto-MD-bench) |  | Some SEER and PhysioNet data require authorization. Check sources by task. | [Auto-MD-bench](CATALOG.md#b-d134) |
| <a id="d136"></a>[MedDecide-Bench](https://huggingface.co/datasets/abhinand/MedDecide-Bench) | cc0-1.0 | The public release covers 5,988 questions from `confirm_general`. The full evaluation includes several subsets. | [MedDecide-Bench](CATALOG.md#b-d136) |
| <a id="d138"></a>[MedMAP](https://github.com/cerai-iitm/MedMAP) |  | Obtain images and supporting data from each source. MIMIC-CXR requires an application. | [MedMAP](CATALOG.md#b-d138) |
| <a id="d139"></a>[AMIE text consultations](https://www.thefederation.uk/sites/default/files/documents/Station%202%20Scenario%20Pack%20%2816%29.pdf) |  | UK station scripts are available for direct download. Request other scenarios from the research team. | [AMIE text consultations](CATALOG.md#b-d139) |
| <a id="d140"></a>[Multimodal AMIE](https://pmc.ncbi.nlm.nih.gov/articles/PMC13190284/) |  | Skin photographs come from SCIN and ECGs from PTB-XL. The team wrote the clinical documents. Request additional station materials from the authors. | [Multimodal AMIE](CATALOG.md#b-d140) |

## Nonpublic

| Dataset or resource | License | Usage notes | Benchmarks |
| --- | --- | --- | --- |
| <a id="private"></a>[MedHELM nonpublic subsets](https://doi.org/10.1038/s41591-025-04151-2) |  | Institutional agreements and patient privacy protections cover 14 datasets. See the paper's Data availability section. | [MedHELM](CATALOG.md#b-d001) |
| <a id="rlr"></a>[ClinTRACE RLR](https://fairhealth.github.io/clintrace/dataset.html) |  | 184 subscription-only cases are reserved for leaderboard evaluation. Case files are not distributed. | [ClinTRACE](CATALOG.md#b-d037) |

## Unverified

| Dataset or resource | License | Usage notes | Benchmarks |
| --- | --- | --- | --- |
| <a id="d005"></a>[CliMedBench](https://github.com/Optifine-TAT/CliMedBench) |  | The project provides scenario descriptions and supplements. Access to the full question bank is unverified. | [CliMedBench](CATALOG.md#b-d005) |
| <a id="d045"></a>[ClinMAS](https://github.com/HICAI-ZJU/ClinMAS) |  | The software can generate cases. Availability of the full knowledge graph and case collection remains unverified. | [ClinMAS](CATALOG.md#b-d045) |
| <a id="d060"></a>[REAL-MED](https://neurips.cc/virtual/2026/poster/139773) |  | The paper's anonymous repository returned HTTP 401. An alternative download has yet to be verified. | [REAL-MED](CATALOG.md#b-d060) |
| <a id="d100"></a>[CSEDB](https://github.com/Medlinker-MG/CSEDB) |  | The repository provides evaluation results and supplements. Availability of all questions is unconfirmed. | [CSEDB](CATALOG.md#b-d100) |
| <a id="d129"></a>[ObGynLongBench](https://github.com/xiangjun2003/ObgynLongbench) |  | Examples and scoring software are available. Access to complete records is unverified. | [ObGynLongBench](CATALOG.md#b-d129) |
