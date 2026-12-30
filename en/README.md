# Clinical AI and biomedical benchmarks

[Clinical AI](CATALOG.md) · [Biomedical benchmarks](RELATED.md) · [Clinical datasets](DATASETS.md) · [Clinical CSV](../benchmarks.csv) · [Biomedical CSV](../related.csv) · [Search methods](METHODS.md) · [2024 edition](https://github.com/mesomer/Collection-of-healthcare-benchmark/blob/7f27181547b9f62e07a4303c7ea2e482c3d3eb0f/README.md) · [Chinese edition](../README.md)

As of 29 December 2026, the [clinical AI catalog](CATALOG.md) covers 140 studies and data resources for medical language models, multimodal models and healthcare agents. The [biomedical catalog](RELATED.md) covers 184 entries across 26 fields, including 57 benchmarks, 66 challenges and 61 reference datasets, comparative studies and evaluation platforms.

## Biomedical benchmarks

| Research area | Fields |
| --- | --- |
| Basic and translational medicine | [Human genetics](RELATED.md#genetics) · [Single-cell analysis](RELATED.md#single) · [Spatial omics](RELATED.md#spatial) · [Digital pathology](RELATED.md#micro) · [Drug design](RELATED.md#drug) |
| Diagnosis and treatment | [Image reconstruction and segmentation](RELATED.md#imaging) · [Diagnostic radiology](RELATED.md#radiology) · [Orthopedics](RELATED.md#msk) · [Ophthalmology, dermatology and dentistry](RELATED.md#special) · [Ultrasound](RELATED.md#ultrasound) · [Radiotherapy](RELATED.md#rt) · [Surgery](RELATED.md#surgery) |
| Monitoring and rehabilitation | [Critical care and prognosis](RELATED.md#ehr) · [ECG and monitoring](RELATED.md#signal) · [Sleep and brain–computer interfaces](RELATED.md#neuro) · [Mental health and cognition](RELATED.md#mental) · [Rehabilitation](RELATED.md#rehab) · [Activity and nutrition](RELATED.md#activity) |
| Population health and medical research | [Public health](RELATED.md#public) · [Environmental and food safety](RELATED.md#environment) · [Treatment effects and drug safety](RELATED.md#causal) · [Systematic reviews](RELATED.md#evidence) |
| Medical informatics and engineering | [Terminology and coding](RELATED.md#coding) · [Multicenter data sharing](RELATED.md#privacy) · [Medical devices](RELATED.md#device) · [Medical electronics](RELATED.md#circuit) |

## Clinical AI

The catalog groups studies primarily by clinical or research task, with separate sections for imaging and video, and for audio and physiological signals. The same case can test different skills. Check the evaluation format when choosing a study.

| Area | Representative benchmarks |
| --- | --- |
| [General benchmarks](CATALOG.md#g1) | MedHELM, MedBench, CMB |
| [Medical examinations](CATALOG.md#g2) | MedQA, AfriMed-QA, MedXpertQA |
| [Literature retrieval and evidence-based QA](CATALOG.md#g3) | PubMedQA, MIRAGE, M3Retrieve |
| [Clinical records and information extraction](CATALOG.md#g4) | BRIDGE, CBLUE, EHR-ChatQA |
| [Diagnosis and treatment decisions](CATALOG.md#g5) | DiagnosisArena, MIMIC-CDM, MTBBench |
| [History taking and clinical skills](CATALOG.md#g6) | CRAFT-MD, MediQ, AgentClinic |
| [Health advice and patient education](CATALOG.md#g7) | HealthBench, DischargeSim, HELPMed |
| [Medical AI agents](CATALOG.md#g8) | MedAgentBench, MedAgentBoard, MedUIGym |
| [Medical imaging and video](CATALOG.md#g9) | GMAI-MMBench, EndoSCOP-V, MedFlowBench |
| [Clinical audio and physiological signals](CATALOG.md#g10) | MedMosaic, HEARTS |
| [Patient safety and bias](CATALOG.md#g11) | MEDEC, CSEDB, CLINIC |

Among Chinese-language benchmarks, [CMedTEB](CATALOG.md#b-d121) compares medical literature retrieval and ranking, [CMedCalc-Bench](CATALOG.md#b-d116) checks clinical calculations step by step, and [MedFact](CATALOG.md#b-d117) breaks answers into individual claims for fact-checking.

## Medical imaging and video

VQA-RAD and SLAKE are common choices for radiology question answering. CXR-QBA provides region annotations for checking which lesion an answer refers to. ReXVal tests how well automated report scores reflect the number of clinically significant errors identified by radiologists.

[MedMultiBench](CATALOG.md#b-d122) requires joint interpretation of several images, such as studies of the same patient at different times. [Multimodal AMIE](CATALOG.md#b-d140) assesses image interpretation during a consultation. It examines when a clinician or model asks for photographs, ECGs or clinical documents and how it combines those findings with the patient's history.

MedVidQA asks models to locate the segment of a teaching video that answers a question. EndoSCOP-V poses successive questions about gastrointestinal endoscopy footage and supplies the reference answers to earlier questions in later turns.

## Comparing consultation studies

HealthBench and MediQ both use multi-turn conversations, but the history available to the model differs. In HealthBench, the model continues an existing conversation. Physicians write a rubric for each case. In MediQ, the model starts with partial information and decides what to ask next and when to make a diagnosis. To study whether assistance helps patients decide when to seek care, see the HELPMed randomized trial. The researchers recorded participants' final decisions.

## Evaluating medical AI agents

For a simulated order, check the requested order and every other change to the record during the same period. Suppose an agent places the correct order in 80 of 100 tasks but also orders unnecessary tests in six of those 80. If the protocol prohibits additional orders, only 74 tasks pass. The other 20 tasks still need review to count all violations.

| Research question | What to record | How to compare |
| --- | --- | --- |
| Was the history adequate? | Rate of missing key facts, follow-up turns and unnecessary tests | Use the same case with the full history provided up front and with the history elicited step by step. |
| Was the order executed correctly? | Patient, medication, dose, duplicate orders and recovery from failure | Start from identical simulated records and compare each entry before and after the action. |
| Does the agent revise its judgment as the patient's condition changes? | Time to correct a diagnosis and frequency of reliance on outdated information | Fix the evidence available at each encounter and vary access to previous records. |
| What does collaboration among agents add? | Accuracy, inference costs and elapsed time | Use the same base model, allow the single model multiple attempts and hold total cost fixed. |
| Which patients need referral? | Missed referrals among patients who need one and unnecessary referrals among those who do not | Have clinicians determine indications independently, then compare each recommendation with their judgment. |
| How consistent are the results? | Proportion of cases completed successfully on every run | Record the number of runs per case and the versions of the patient simulator and scoring model. |

Keep all visits by a given patient in the same training or test split. Evaluate writes in a test environment isolated from clinical systems.

## Updating the catalogs

Register clinical evaluations in [benchmarks.csv](../benchmarks.csv) and link datasets by benchmark name in [datasets.csv](../datasets.csv). Give each benchmark's primary dataset a lowercase `d` followed by a number. List the benchmark first in the associated evaluations field. Separate any other benchmarks using the same data with semicolons. Use English abbreviations as identifiers for shared source databases.

Register biomedical entries in [related.csv](../related.csv). Choose a field based on the primary task and include the type, source and access conditions. Running `python3 build.py` from the repository root generates the three Chinese catalogs. The English pages in `en/` are maintained separately. See the [search log](METHODS.md) for inclusion criteria and search dates.
