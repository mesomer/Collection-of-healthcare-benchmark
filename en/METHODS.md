# Search strategy and inclusion criteria

[Home](README.md) · [Clinical AI](CATALOG.md) · [Biomedical benchmarks](RELATED.md) · [Biomedical search log](#biomed-search) · [Chinese edition](../METHODS.md)

The clinical AI catalog covers the period from [the repository's creation on 9 November 2024](https://github.com/mesomer/Collection-of-healthcare-benchmark/commit/4b25101) through 29 December 2026. It retains the 11 original entries and adds earlier benchmarks still widely used for comparison. It covers medical language models, multimodal models and agents in tasks for patients, clinical teams and medical researchers. The clinical catalog excludes standalone image segmentation and molecular property prediction, as well as studies that report model scores without a reusable evaluation design.

## How studies enter the catalog

1. Priority goes to studies with data, code, an executable environment or a clear scoring protocol. Sources include high-impact medical journals and major AI and medical informatics conferences. We also prioritize work on Chinese, other languages and regions underrepresented in English-language research, and rarely studied clinical settings. The catalog distinguishes main conference papers, Findings papers and workshops. A conference listing can establish eligibility.
2. We compare titles, task origins and versions to consolidate duplicate records. Where available, we use the formally published version. MedAgentBench v2 has 300 new tasks and merits a separate entry. Suites and component benchmarks may share examples, so remove duplicates before aggregating sample sizes.
3. For arXiv-only work, the threshold for high citation impact in this search was **at least 100 citations on a single Semantic Scholar record**. We did not pool counts across versions. An exception applies to work first submitted from 29 September through 29 December 2026 by authors affiliated with the institutions listed below. We group those papers by task and record the initial submission date and affiliations. The editors selected institutions based on research reputation in medicine and computer science, without a numerical ranking cutoff.
4. Citation counts reflect the search on 29 December 2026. They appear for selected representative works and for preprints requiring citation evidence. The threshold does not apply to newly published journal or conference papers. Publication and conference years can differ from preprint dates.

### Preprint checks

[HealthBench](https://arxiv.org/abs/2505.08775) was first submitted on 13 May 2025. Its [Semantic Scholar record](https://www.semanticscholar.org/paper/01ea7fbc2604679dd80bf6271a64dc19cc5f0390) showed 658 citations. Models continue an existing multi-turn conversation, and physicians write a scoring rubric for each case.

The recent preprint search covered 29 September through 29 December 2026, inclusive. The affiliations and dates below come from the author lists and submission records of the first versions.

| Study | First submitted | Selected affiliations | Evaluation focus |
| --- | --- | --- | --- |
| [Auto-MD-bench](https://arxiv.org/pdf/2610.25069v1) | 2026-10-18 | National University of Singapore, Zhejiang University | Discrimination, calibration error and performance across hospitals |
| [TrialDesignBench](https://arxiv.org/pdf/2611.12640v1) | 2026-11-09 | University of Pennsylvania, MD Anderson Cancer Center | Trial classification and agreement with experts on design choices |
| [WARD](https://arxiv.org/pdf/2611.29243v1) | 2026-11-22 | Carnegie Mellon University, Tsinghua University | Timely updates to patient status and action after recognizing evidence |
| [MedUIGym](https://arxiv.org/pdf/2611.30983v1) | 2026-11-23 | Zhejiang University | Performance gap between graphical interfaces and direct tool calls |
| [MedDecide-Bench](https://arxiv.org/pdf/2611.39842v1) | 2026-11-29 | Georgia Institute of Technology | Accuracy, probability calibration and reasoning time |
| [DiagRare-Bench](https://arxiv.org/pdf/2612.01020v1) | 2026-12-01 | Georgia Institute of Technology, Emory University | How prevalence and individual evidence affect diagnostic rankings |
| [ClinTRACE](https://arxiv.org/pdf/2612.29148v1) | 2026-12-17 | University of Illinois Urbana-Champaign | Revising clinical judgments as evidence accumulates |
| [MedMAP](https://arxiv.org/pdf/2612.43870v1) | 2026-12-27 | Indian Institute of Technology Madras, Google DeepMind | Comparison of predictions under a fixed privacy budget |

The authors presented [TrialDesignBench](https://github.com/hanktang-research/TrialDesignBench) at the NeurIPS 2026 WMHS workshop. The catalog uses trial counts and reference designs from the second repository release.

After checking the NeurIPS 2026 program, we listed [M4Bench](https://neurips.cc/virtual/2026/poster/139625) and [TrialAgentBench](https://neurips.cc/virtual/2026/poster/139604) as conference papers.

## Search log

Counts are specific to each database. A paper can appear in several sources. The editors screened topics and abstracts, then checked full texts and project materials for the leading candidates.

- [Semantic Scholar](https://api.semanticscholar.org/api-docs/graph) was queried through `/graph/v1/paper/search/bulk`, sorted by `citationCount:desc`, taking the first batch of up to 1,000 records per query. The 27 successful queries returned 16,738 records, or 13,738 unique paper IDs. Broad searches covered 2024–2026 and searches by name went back to 2017. Rate limits blocked three queries (`patient simulation LLM`, `agentclinic` and `GMAI-MMBench`). We checked the corresponding entries against topic searches and published papers.
- [Europe PMC](https://europepmc.org/RestfulWebService) returned 967 and 201 records for two queries, yielding 1,145 unique record IDs. Both queries included `AND FIRST_PDATE:[2024-11-09 TO 2026-12-29]`.
- [arXiv](https://info.arxiv.org/help/api/user-manual.html) returned 169 and 87 records for two recent searches, yielding 235 unique records. Both queries included `AND submittedDate:[202609290000 TO 202612292359]` and used submission date for sorting.
- We also searched [ACL Anthology](https://aclanthology.org/anthology.bib.gz), [NeurIPS](https://neurips.cc/virtual/2026/papers.html), [ICML](https://icml.cc/virtual/2026/papers.html) and [ICLR](https://iclr.cc/virtual/2026/papers.html), then checked records against [Crossref](https://search.crossref.org/), publishers, GitHub and Hugging Face. The anonymous link in the REAL-MED paper returned HTTP 401, so the catalog links only to the conference page.

### Semantic Scholar search terms

Each phrase was searched separately. Only successful queries are listed.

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

### Europe PMC queries

```text
(TITLE:benchmark* OR TITLE:evaluat*) AND (TITLE:medical OR TITLE:clinical OR TITLE:healthcare OR TITLE:health) AND (TITLE_ABS:"large language" OR TITLE_ABS:agentic)

TITLE_ABS:benchmark* AND (TITLE_ABS:agent OR TITLE_ABS:agents) AND (TITLE:medical OR TITLE:clinical OR TITLE:healthcare OR TITLE:patient OR TITLE:diagnos*)
```

### arXiv queries

```text
(ti:benchmark OR ti:bench) AND (abs:clinical OR abs:medical OR abs:healthcare)

(ti:agent OR ti:agents OR ti:agentic) AND (abs:medical OR abs:clinical) AND abs:benchmark
```

## Classification

[Bedi et al.'s systematic review in JAMA](https://doi.org/10.1001/jama.2024.21700) analyzed 519 studies by medical task, language processing task, evaluation dimension and medical specialty. [Lee et al.'s scoping review in npj Digital Medicine](https://doi.org/10.1038/s41746-026-02567-9) examined dataset construction and evaluation methods in 55 studies.

Drawing on both reviews, the catalog records the purpose of a study separately from its evaluation format. MIMIC-CDM asks models to order tests and make care decisions, placing it under Diagnosis and treatment decisions. MedAgentBench requires actions in an EHR system, placing it under Medical AI agents. The sections on imaging and video and on clinical audio and physiological signals let readers look up studies by data type. Patient safety and bias includes studies such as CARES on the reliability of vision models. Suites spanning several task families appear under General benchmarks.

The Format column describes how models receive information or perform tasks. Fixed input can include a complete transcript of a multi-turn conversation. In a simulated interaction, a model's questions or actions change what it sees next. Publication status appears only in the source column.

## Supplementary search for multimodal studies (29 December 2026)

We searched the NeurIPS 2025 and 2026, ICLR 2026 and ICML 2026 programs by examination type and task. Terms included radiology, X-ray, ultrasound, pathology, fundus, endoscopy, dental, medical video, visual question answering and grounding. We also traced datasets for video localization, radiology QA, captioning and report evaluation through ACL Anthology, Scientific Data and PhysioNet.

This search added 23 entries. Nineteen appear under Medical imaging and video. The remaining four are TCM-Ladder, a traditional Chinese medicine exam with video questions, CHAMPS, which combines several sources to infer causes of child deaths, and two medical agent studies. ReXVal evaluates report scoring against radiologists' error annotations. ROCOv2 pairs radiological images with captions.

<a id="search3"></a>

## Three independent follow-up searches (29 December 2026)

Each search produced its own candidate list. We compared papers, tasks and data sources with existing entries. Candidate counts reflect each database's deduplication rules. Additions count only evaluations entering the clinical catalog for the first time.

| Source | Candidates | Additions | Examples |
| --- | ---: | ---: | --- |
| Europe PMC | 451 | 14 | AMEGA for guideline adherence, AMIE for simulated consultations, SonoBench for ultrasound interpretation |
| ACL Anthology | 573 | 21 | CMedCalc-Bench for clinical calculations in Chinese, MedMultiBench for multiple images, PhysAssistBench for EHR tasks |
| arXiv | 132 | 5 | Auto-MD-bench for clinical prediction modeling, DiagRare-Bench for rare disease differential diagnosis, MedMAP for multimodal privacy |

AMIE's text and multimodal consultations have distinct stations and scoring criteria, so each has its own entry. We traced MultiMedQA from the 2025 Med-PaLM 2 paper to the [original 2023 article](https://doi.org/10.1038/s41586-023-06291-2) and counted it once. Only the biomedical subset of OpenScholar, ScholarQA-Bio, is included.

### Round 1. Medical journals and clinical research

We appended `AND FIRST_PDATE:[2024-11-09 TO 2026-12-29]` to the following four Europe PMC queries. They returned 262, 169, 12 and 20 records, respectively. We deduplicated by DOI, falling back to record ID when a DOI was unavailable. The fourth query targeted papers with diagnosis or clinical reasoning in the title.

```text
TITLE_ABS:(benchmark OR dataset) AND TITLE:("large language" OR "vision-language" OR "multimodal" OR "language models") AND (JOURNAL:"Nature Medicine" OR JOURNAL:"Nature" OR JOURNAL:"Nature Communications" OR JOURNAL:"npj Digital Medicine" OR JOURNAL:"NEJM AI" OR JOURNAL:"The Lancet Digital Health" OR JOURNAL:"JAMA" OR JOURNAL:"Scientific Data")

TITLE:(benchmark* OR dataset*) AND TITLE:(radiology OR pathology OR surgery OR surgical OR diagnosis OR diagnostic OR reasoning OR "question answering" OR triage) AND TITLE_ABS:("language models" OR "VQA" OR "vision language" OR "LLM")

TITLE_ABS:(benchmark OR evaluation) AND TITLE:(patient OR documentation OR decision OR summarization OR physician OR feedback) AND TITLE_ABS:("language model" OR "large language models") AND CITED:[40 TO 100000]

(TITLE:(diagnostic OR diagnosis OR "clinical reasoning" OR "patient care" OR "primary care") AND TITLE_ABS:("language model" OR "language models" OR "conversational AI")) AND (JOURNAL:"Nature" OR JOURNAL:"Nature Medicine" OR JOURNAL:"NEJM AI" OR JOURNAL:"JAMA" OR JOURNAL:"JAMA Network Open")
```

A separate query for [drug development and medical devices](RELATED.md) with the same date filter returned 84 records. Two were included.

```text
TITLE:(benchmark* OR challenge) AND TITLE:("drug discovery" OR "molecular generation" OR "prosthetic" OR "docking" OR "medical device" OR "surgical robot" OR "surgical video" OR "wearable" OR "molecular property")
```

### Round 2. Computational linguistics conferences

We extracted 2024–2026 entries from the [ACL Anthology bibliography](https://aclanthology.org/anthology.bib.gz), stripped BibTeX braces from titles and matched them case-insensitively against both regular expressions below. We deduplicated by paper URL. All additions from this round appeared in 2025 or 2026. Findings papers are labeled separately.

```text
bench|evaluat|dataset|corpus|assess|testbed|challenge|shared task
medical|clinical|health|patient|physician|radiolog|diagnos|hospital|surgic|EHR\b|patholog|doctor|pharma|medqa|mental health|counseling
```

### Round 3. Recent preprints

The following queries included `AND submittedDate:[202609290000 TO 202612292359]` and returned 118 and 37 records. After merging by arXiv ID, we verified first submission dates, affiliations and conference listings. One of the five additions was a workshop presentation, as detailed in the preprint table above.

```text
(ti:bench* OR ti:evaluat*) AND (ti:EHR OR ti:patient OR ti:diagnostic OR ti:physician OR ti:healthcare OR ti:clinical OR ti:medical)

(ti:bench* OR ti:evaluat*) AND (ti:radiology OR ti:reasoning OR ti:pathology OR ti:video OR ti:imaging OR ti:surgical) AND (abs:clinical OR abs:medical)
```

<a id="biomed-search"></a>

## Biomedical search log (29 December 2026)

The [biomedical catalog](RELATED.md) starts from specific measurement questions in clinical and biomedical research. They range from genetic variation, tissue sections, medical devices and patient follow-up to regional demand for care and population exposure to environmental hazards. We prioritize projects with public task definitions, data access information, reference measurements or scoring software. Comparative studies must specify the study population or materials, methods compared and reference standard.

### Journal search

We ran 12 title searches in [Europe PMC](https://europepmc.org/RestfulWebService), sorting by descending citation count and taking up to 1,000 records per search. The searches returned 5,221 records, or 5,040 after deduplication by DOI or, when unavailable, record ID. We screened titles and publication venues before reviewing abstracts, full texts or project materials for selected candidates. We excluded papers that used “challenge” to describe a clinical difficulty without comparing methods. These searches contributed 40 entries.

Substitute each row of terms for `{topic}` in the query below. The table shows the result count for each search. We supplemented title searches with project names, professional society challenges and data platforms.

```text
TITLE:(benchmark* OR challenge* OR "comparative evaluation") AND TITLE:({topic}) AND FIRST_PDATE:[2024-11-09 TO 2026-12-29]
```

| Search terms | Results |
| --- | ---: |
| `"single-cell" OR "single cell" OR "spatial transcriptomics" OR "bulk RNA" OR "cytometry"` | 249 |
| `"human genome" OR "variant calling" OR "human genetic" OR "variant interpretation" OR "genetic risk" OR "polygenic" OR "rare disease" OR "somatic variant"` | 100 |
| `"microscopy" OR "cell tracking" OR "nuclei" OR "histopathology" OR "computational pathology" OR "digital pathology"` | 149 |
| `"treatment effect" OR "survival analysis" OR "survival prediction" OR "clinical trials" OR "causal inference" OR "real-world evidence"` | 202 |
| `"population health" OR "public health" OR "epidemic forecasting" OR "hospital admissions" OR "air pollution" OR "healthcare utilization" OR "mortality forecasting"` | 489 |
| `"rehabilitation" OR "human activity recognition" OR "biomechanics" OR "gait" OR "fall detection" OR "wearable" OR "exercise recognition"` | 279 |
| `"sleep" OR "seizure" OR "brain-computer" OR "EEG" OR "brain imaging" OR "Alzheimer" OR "neuroimaging" OR "Parkinson"` | 274 |
| `"radiotherapy" OR "radiation therapy" OR "surgical" OR "endoscopy" OR "medical registration" OR "image registration" OR "image reconstruction"` | 869 |
| `"electronic health record" OR "intensive care" OR "health records" OR "clinical prediction" OR "healthcare time series" OR "healthcare data" OR "patient trajectories"` | 206 |
| `"nutrition" OR "mental health" OR "depression" OR "health equity" OR "fairness" OR "de-identification" OR "synthetic health" OR "mental workload"` | 897 |
| `"ophthalmology" OR "retinal" OR "glaucoma" OR "dermatology" OR "dermoscopy" OR "chest x-ray" OR "dental" OR "mammography" OR "ultrasound"` | 734 |
| `"systematic review" OR "biomedical information extraction" OR "biomedical text mining" OR "medical coding" OR "biomedical named entity" OR "evidence synthesis"` | 773 |

### Challenges, benchmark collections and reference data

We also searched by task on [PhysioNet](https://physionet.org/challenge/), [RSNA](https://www.rsna.org/artificial-intelligence/ai-image-challenge), [Open Problems](https://openproblems.bio/benchmarks/), [UCI](https://archive.ics.uci.edu/), [TREC](https://www.trec-cds.org/), [DrivenData](https://www.drivendata.org/competitions/) and maintainers' sites, including widely used benchmarks that predate the repository. Evidence came from original challenge rules, published papers or released datasets and evaluation code. By primary source, these searches contributed 124 entries. Together with the 40 journal search additions and 20 earlier entries, the catalog contains 184 records.

A project's paper, dataset and scoring code share one entry. Recurring challenges with substantially the same task, such as ISIC, are grouped together. Changes in prediction target or reference standard warrant separate entries. For example, PhysioNet 2024 evaluated ECG digitization and PhysioNet 2025 evaluated Chagas disease screening. The clinical and biomedical catalogs count tasks independently. When pooling sample sizes, deduplicate any shared images, records or participants.
