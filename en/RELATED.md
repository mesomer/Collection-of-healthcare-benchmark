# Biomedical benchmarks and data resources

[Home](README.md) · [Clinical AI benchmarks](CATALOG.md) · [Download CSV](../related.csv) · [Search methods](METHODS.md#biomed-search) · [Chinese edition](../RELATED.md)

This catalog covers 26 fields and 184 entries, including 57 benchmarks, 66 challenges, 46 datasets, 13 comparative studies and two platforms.

For reproducible tasks, start with **benchmarks** and **challenges**. **Datasets** provide annotations, follow-up records or experimental measurements. **Studies** compare approaches under common conditions. **Platforms** support evaluation across cohorts or institutions. The tables also suggest analyses these materials can support.

| Field | Entries | Field | Entries |
| --- | ---: | --- | ---: |
| [Human genetics and disease risk](#genetics) | 5 | [Single-cell and transcriptomic analysis](#single) | 8 |
| [Spatial omics and tissue imaging](#spatial) | 7 | [Microscopy and digital pathology](#micro) | 12 |
| [Molecular properties and drug design](#drug) | 6 | [Clinical trials, treatment effects and drug safety](#causal) | 6 |
| [Image reconstruction and organ segmentation](#imaging) | 6 | [Diagnostic radiology and breast screening](#radiology) | 10 |
| [Musculoskeletal imaging and bone age](#msk) | 5 | [Ophthalmology, dermatology and dentistry](#special) | 10 |
| [Ultrasound measurements and obstetric imaging](#ultrasound) | 4 | [Radiotherapy planning](#rt) | 4 |
| [Surgical video, robotics and follow-up](#surgery) | 9 | [Electronic health records, intensive care and prognosis](#ehr) | 9 |
| [ECG, heart sounds and bedside monitoring](#signal) | 14 | [Sleep, neurology and brain–computer interfaces](#neuro) | 12 |
| [Mental health and cognition](#mental) | 5 | [Rehabilitation, motor function and falls](#rehab) | 8 |
| [Daily activity, nutrition and blood glucose](#activity) | 7 | [Public health and demand for care](#public) | 6 |
| [Environmental exposure, drinking water and food safety](#environment) | 5 | [Systematic reviews and evidence-based medicine](#evidence) | 6 |
| [Medical terminology, coding and text annotation](#coding) | 7 | [Multicenter collaboration and health data sharing](#privacy) | 4 |
| [Medical device design and validation](#device) | 6 | [Analog circuits and printed circuit board design](#circuit) | 3 |

<a id="genetics"></a>

## Human genetics and disease risk

Variant calls can be checked against a reference genome one site at a time. For polygenic risk scores, also test how well predictions generalize across populations.

| Name and source | Type | Task and comparison | Resources and access |
| --- | --- | --- | --- |
| [Genome in a Bottle](https://www.nist.gov/programs-projects/genome-bottle) | Dataset | Count missed and spurious calls by genomic region against validated human variants. | NIST publishes reference samples and high-confidence regions. [hap.py](https://github.com/Illumina/hap.py) provides comparison tools. |
| [GIAB · CMRG](https://github.com/usnistgov/giab-cmrg-benchmarkset) | Benchmark | Compare variant detection in structurally complex disease genes with detection in standard regions. | NIST documents construction of the benchmark sets. |
| [HG002 diploid benchmark · Cell 2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC13456413/) | Benchmark | Check previously uncovered regions and sex chromosomes against a telomere-to-telomere diploid reference. | The paper specifies coverage and reference versions. |
| [CAGI](https://genomeinterpretation.org/) | Challenge | Predict genotype–phenotype relationships before organizers release experimental or clinical results for scoring. | Each round specifies its data and terms of use. |
| [PGS-hub · Nature Communications 2026](https://doi.org/10.1038/s41467-026-68599-7) | Benchmark | Compare 13 polygenic scoring methods across 36 UK Biobank traits, stratified by ancestry. | [Analysis code](https://github.com/xinyu-c9/PGS-hub_offline) is public. Apply to UK Biobank for individual records. |

<a id="single"></a>

## Single-cell and transcriptomic analysis

Integrating data across laboratories requires removing batch effects while preserving differences between cell types.

| Name and source | Type | Task and comparison | Resources and access |
| --- | --- | --- | --- |
| [Open Problems · Nature Biotechnology 2025](https://doi.org/10.1038/s41587-025-02694-w) | Benchmark | Compare cell annotation, denoising, dimensionality reduction and batch integration on common datasets. | [Task leaderboards](https://openproblems.bio/benchmarks/) list datasets, metrics and releases. |
| [scIB](https://github.com/theislab/scib) | Benchmark | Assess batch mixing alongside preservation of cell types, developmental trajectories and other biological features. | [Metric implementations](https://github.com/YosefLab/scib-metrics) are maintained separately from the study code. |
| [DANCE](https://github.com/OmicsML/dance) | Benchmark | Compare cell annotation, clustering and multimodal integration on common splits. | The repository lists data and reference results by task. |
| [omnideconv · Genome Biology 2026](https://doi.org/10.1186/s13059-026-03955-w) | Benchmark | Estimate cell proportions from bulk tissue expression and measure deviations from known compositions. | [deconvBench](https://github.com/omnideconv/deconvBench) provides comparison software. |
| [SCMBench · Nature Communications 2026](https://doi.org/10.1038/s41467-026-72570-x) | Benchmark | Compare 23 methods for multi-omics integration accuracy and biomarker detection. | [Code and data documentation](https://github.com/ml4bio/SCMBench) |
| [Ambient RNA correction · Nature Communications 2026](https://doi.org/10.1038/s41467-026-77458-4) | Study | Measure background removal and preservation of true expression in simulated and experimental data. | [Data and analysis code](https://github.com/nieyage/Benchmarking_Ambient_RNA) |
| [LongBench · Nature Methods 2026](https://doi.org/10.1038/s41592-026-03353-x) | Dataset | Use matched sequencing data from eight human lung cancer cell lines to compare transcript isoform identification and quantification. | [Matched data and spike-in controls](https://github.com/mritchielab/LongBench.io), GEO accession GSE303762. |
| [Agents for single-cell analysis · Genome Biology 2026](https://doi.org/10.1186/s13059-026-03998-z) | Benchmark | 50 real-world tasks testing program execution, knowledge application, collaboration and output quality separately. | [Task data and scoring code](https://github.com/lyyang01/bioagent-benchmark) |

<a id="spatial"></a>

## Spatial omics and tissue imaging

Adjacent sections from one specimen allow comparisons across platforms. Analysis across sections also requires spatial alignment and identification of tissue regions.

| Name and source | Type | Task and comparison | Resources and access |
| --- | --- | --- | --- |
| [Spatial transcriptomics platforms in human tumors · Nature Communications 2025](https://doi.org/10.1038/s41467-025-64292-3) | Study | Compare transcript detection, localization and cellular resolution across four platforms on comparable tumor tissues. | [BioImage Archive](https://www.ebi.ac.uk/biostudies/bioimages/studies/S-BIAD1900), accession S-BIAD1900. |
| [Imaging of paraffin-embedded tissue · Nature Communications 2025](https://doi.org/10.1038/s41467-025-64990-y) | Study | Compare sensitivity and specificity across three platforms using serial sections of tumor and normal tissue microarrays. | [Evaluation code](https://github.com/broadinstitute/ist_benchmarking) |
| [SpatialBenchVisium · Genome Biology 2025](https://doi.org/10.1186/s13059-025-03543-4) | Dataset | Use replicates to compare tissue partitioning, detection of spatially variable genes and estimation of cell composition. | [Data index and analysis code](https://github.com/mritchielab/SpatialBenchVisium) |
| [iSTBench · Genome Biology 2025](https://doi.org/10.1186/s13059-025-03796-z) | Benchmark | Compare 12 methods for integrating multiple sections across 19 datasets. Examine how alignment errors affect downstream analyses. | [Comparison code for four tasks](https://github.com/bm2-lab/iSTBench) |
| [Cell segmentation in spatial transcriptomics · Nature Methods 2026](https://doi.org/10.1038/s41592-026-03272-x) | Study | Compare segmentation using images alone, expression alone or both on 15 datasets from five technologies. | [Comparison code for 11 methods](https://github.com/TranslationalBioinformaticsUnit/Benchmarking-SegmentationMethods-ST) |
| [ST-CNABench · Nature Communications 2026](https://doi.org/10.1038/s41467-026-77500-5) | Benchmark | Compare nine copy number alteration inference methods on 69 sections from six cancer types. | [Data sources and evaluation code](https://github.com/YangLabHKUST/ST-CNABench) |
| [SpaBEAT · Genome Biology 2026](https://doi.org/10.1186/s13059-026-04281-x) | Benchmark | Correct batch effects in spatial expression data and check preservation of tissue architecture. | [Code and replication experiments](https://github.com/sduhoulab/SpaBEAT) |

<a id="micro"></a>

## Microscopy and digital pathology

Cell boundaries, patches containing lesions and whole-slide diagnoses require annotations at different scales. Keep all patches from one patient in the same split.

| Name and source | Type | Task and comparison | Resources and access |
| --- | --- | --- | --- |
| [Broad Bioimage Benchmark Collection](https://bbbc.broadinstitute.org/) | Dataset | Compare cell counts, object localization and segmentation in microscopy images by task. | Each collection lists images, reference annotations and citation requirements. |
| [Cell Tracking Challenge](https://celltrackingchallenge.net/) | Challenge | Score segmentation, tracking and division detection separately against frame-level masks and cell lineages. | The challenge site provides training data, metrics and leaderboards. |
| [LIVECell](https://github.com/sartorius-research/LIVECell) | Dataset | Separate touching cells in label-free phase-contrast images and compare instance segmentation by cell line. | The repository explains how to download images and annotations. |
| [NeurIPS 2022 Cell Segmentation](https://github.com/JunMa11/NeurIPS-CellSeg) | Challenge | Compare cell segmentation across imaging modalities and tissue sources. | The authors supply a baseline model and sample submission. |
| [3D liver microscopy · Scientific Data 2026](https://doi.org/10.1038/s41597-026-08208-w) | Dataset | Compare 3D analysis errors by anatomical structure using real and simulated multiphoton images. | [Data documentation and analysis code](https://github.com/BioDecodingLab/DenseTissueAnalysis) |
| [PanNuke](https://warwick.ac.uk/fac/cross_fac/tia/data/pannuke/) | Dataset | Outline and classify nuclei on histology slides. Evaluate by tissue and cell type. | Warwick provides data folds and mask documentation. |
| [PatchCamelyon](https://github.com/basveeling/pcam) | Benchmark | Determine whether the center of a lymph node patch contains metastasis. Compare classifiers on a fixed test set. | Patches, labels and splits are provided. |
| [WILDS · Camelyon17](https://github.com/p-lambda/wilds) | Benchmark | Split pathology patches by hospital to compare metastasis detection within and across hospitals. | Use the camelyon17 subset of WILDS. |
| [PANDA](https://github.com/DIAGNijmegen/panda-challenge) | Challenge | Grade cancer in prostate biopsy slides and measure weighted agreement with pathologists' ISUP grades. | The competition repository lists development and validation sources. |
| [Feature extractors for histopathology · Nature Biomedical Engineering 2025](https://doi.org/10.1038/s41551-025-01516-3) | Study | Compare slide-level predictions from 19 models on 13 cohorts with lung, colorectal, gastric or breast cancer. | Obtain TCGA, CPTAC and other cohorts from their providers. See Zenodo record 15749283 for analysis materials. |
| [PathBench · Nature Communications 2026](https://doi.org/10.1038/s41467-026-76004-6) | Benchmark | Compare how 32 vision and pathology foundation models transfer across tissues and tasks. | [Tasks, data and code](https://github.com/gevaertlab/benchmarking-path-models) |
| [Energy use in digital pathology · npj Digital Medicine 2024](https://doi.org/10.1038/s41746-024-01397-x) | Study | Compare diagnostic performance alongside carbon emissions from training and inference. | Request whole-slide images from the Institute of Pathology at RWTH Aachen University. |

<a id="drug"></a>

## Molecular properties and drug design

Scaffold splits reduce the chance that structurally similar molecules appear in both training and test sets. Generation tasks also assess the diversity and validity of candidates.

| Name and source | Type | Task and comparison | Resources and access |
| --- | --- | --- | --- |
| [MoleculeNet · Chemical Science 2018](https://doi.org/10.1039/C7SC02664A) | Benchmark | Predict properties such as solubility and toxicity. Compare errors for regression and use ROC-AUC or PR-AUC as appropriate for each classification subset. | [Abstract](https://pubmed.ncbi.nlm.nih.gov/29629118/) · [DeepChem loaders](https://deepchem.readthedocs.io/en/latest/api_reference/moleculenet.html) specify splits and metrics for each subset. |
| [Therapeutics Data Commons · NeurIPS 2021](https://datasets-benchmarks-proceedings.neurips.cc/paper_files/paper/2021/hash/4c56ff4ce4aaf9573aa5dff913df997a-Abstract-round1.html) | Benchmark | The ADMET suite uses scaffold splits to evaluate absorption, distribution, metabolism, excretion and toxicity. The docking suite limits scoring calls. | [ADMET](https://tdcommons.ai/benchmark/admet_group/overview/) and [Docking](https://tdcommons.ai/benchmark/docking_group/overview/) provide separate tasks, datasets and scoring rules. |
| [GuacaMol · JCIM 2019](https://doi.org/10.1021/acs.jcim.8b00839) | Benchmark | Distribution learning compares structures and properties of generated molecules with a reference set. Goal-directed tasks test predefined criteria. | [Abstract](https://pubmed.ncbi.nlm.nih.gov/30887799/) · [Evaluation code and reference data](https://github.com/BenevolentAI/guacamol) |
| [MOSES · Frontiers in Pharmacology 2020](https://doi.org/10.3389/fphar.2020.565644) | Benchmark | Check validity, uniqueness, novelty and internal diversity to detect concentration around a few similar structures. | [Splits and metric implementations](https://github.com/molecularsets/moses) |
| [PoseBusters · Chemical Science 2024](https://doi.org/10.1039/D3SC04185A) | Benchmark | Assess bond lengths, geometry and atomic clashes alongside pose error. Count poses close to the reference that fail physical checks. | [Abstract](https://pubmed.ncbi.nlm.nih.gov/38425520/) · [Validation tools and data documentation](https://github.com/maabuu/posebusters) |
| [Molecular property prediction · JCTC 2026](https://doi.org/10.1021/acs.jctc.5c02081) | Study | Compare predictions of quantum, physicochemical, physiological and biophysical properties under different train/test splits. | [Data, scripts and experimental configurations](https://github.com/Zongru-Li/Survey-and-Benchmarks-of-DL-for-Molecular-Property-Prediction-in-the-Foundation-Model-Era) |

<a id="causal"></a>

## Clinical trials, treatment effects and drug safety

Only the outcome under the treatment a patient actually received is observable. Semi-synthetic studies retain patient covariates and generate outcomes with known treatment effects against which estimates can be checked.

| Name and source | Type | Task and comparison | Resources and access |
| --- | --- | --- | --- |
| [Trial Outcome Prediction](https://github.com/futianfan/clinical-trial-outcome-prediction) | Benchmark | Predict trial success from trial design, drug and disease information. Compare results by phase. | The HINT repository provides TOP data and baseline models. |
| [ACIC 2016](https://github.com/vdorie/aciccomp) | Challenge | Estimate average treatment effects in simulated scenarios and compare bias and interval coverage. | aciccomp2016 provides challenge data and R tools. |
| [IHDP semi-synthetic benchmark](https://github.com/AMLab-Amsterdam/CEVAE) | Benchmark | Compare individual treatment effect estimates using covariates from participants in an early intervention program. | CEVAE provides repeated experiments. [CATENets](https://github.com/AliciaCurth/CATENets) includes additional methods. |
| [OHDSI MethodEvaluation](https://github.com/OHDSI/MethodEvaluation) | Benchmark | Use known drug–outcome controls to evaluate relative risk estimates, comparing false positive rates and confidence interval coverage. | Reference sets and evaluation code are available. Obtain observational data separately. |
| [TREC Clinical Trials 2022](https://www.trec-cds.org/2022.html) | Challenge | Retrieve trials from patient histories and measure how highly eligible trials rank. | The track provides case topics, a trial collection and relevance judgments. |
| [TREC Precision Medicine 2019](https://www.trec-cds.org/2019.html) | Challenge | Find publications and trials using disease and genetic information. Evaluate each retrieval task separately. | The archive provides topics, judgments and results from past editions. |

<a id="imaging"></a>

## Image reconstruction and organ segmentation

Reconstruction studies compare images recovered from raw signals with reference images. Segmentation studies compare anatomical boundaries, usually reporting both overlap and surface distance.

| Name and source | Type | Task and comparison | Resources and access |
| --- | --- | --- | --- |
| [fastMRI](https://github.com/facebookresearch/fastMRI) | Benchmark | Reconstruct knee or brain images from undersampled MRI signals and compare structural similarity by acceleration factor. | The repository provides baselines and evaluation code. Apply separately for raw data. |
| [Medical Segmentation Decathlon](https://medicaldecathlon.com/) | Challenge | Use one method for ten segmentation tasks spanning organs, lesions and imaging modalities. | The challenge page provides training data and task-specific criteria. |
| [BraTS 2020](https://www.med.upenn.edu/cbica/brats2020/) | Challenge | Delineate whole tumor, tumor core and enhancing regions on multisequence brain MRI. Report overlap and boundary distances separately. | The University of Pennsylvania archives the tasks and access instructions for this edition. |
| [KiTS23](https://kits-challenge.org/kits23/) | Challenge | Distinguish kidneys, tumors and cysts on abdominal CT. Compare volumetric overlap and surface distance. | The challenge site links to annotation rules, data and software. |
| [TotalSegmentator](https://github.com/wasserth/TotalSegmentator) | Dataset | Compare segmentation by structure against multi-organ CT annotations. Report small organs separately. | The repository distinguishes training data, test data and model releases. |
| [MedMNIST v2](https://github.com/MedMNIST/MedMNIST) | Benchmark | Compare 2D and 3D medical image classification on fixed splits. Report AUC and accuracy for each subset. | The project lists original sources, preprocessing and download links by subset. |

<a id="radiology"></a>

## Diagnostic radiology and breast screening

Detecting an abnormality, locating it on a radiograph and diagnosing the entire examination require different reference annotations. Challenge links point to individual editions. Check the archive for access terms.

| Name and source | Type | Task and comparison | Resources and access |
| --- | --- | --- | --- |
| [CheXpert](https://stanfordmlgroup.github.io/competitions/chexpert/) | Benchmark | Compare multilabel chest radiograph classification and how different treatments of uncertain labels affect AUC. | Stanford provides task definitions and a radiologist-annotated validation reference. |
| [VinDr-CXR](https://physionet.org/content/vindr-cxr/1.0.0/) | Dataset | Compare focal lesion localization and diagnostic classification of entire chest radiographs. | PhysioNet credentials and a data agreement are required for images and radiologist annotations. |
| [CXR-LT](https://physionet.org/content/cxr-lt-iccv-workshop-cvamd/2.0.0/) | Challenge | Detect rare findings in imbalanced chest radiograph data. Compare class-specific average precision and zero-shot classification. | PhysioNet provides labels by season. Obtain images from MIMIC-CXR separately. |
| [RSNA 2018 · Pneumonia](https://www.rsna.org/artificial-intelligence/ai-image-challenge/rsna-pneumonia-detection-challenge-2018) | Challenge | Mark lung opacities on chest radiographs and count detections and false positives at different overlap thresholds. | RSNA provides challenge materials and annotation guidance. |
| [RSNA 2020 · Pulmonary embolism](https://www.rsna.org/artificial-intelligence/ai-image-challenge/rsna-pe-detection-challenge-2020) | Challenge | Detect emboli on CT pulmonary angiograms. Evaluate individual slices and entire examinations separately. | The challenge site lists imaging sources and competition materials. |
| [RSNA 2019 · Intracranial hemorrhage](https://www.rsna.org/artificial-intelligence/ai-image-challenge/rsna-intracranial-hemorrhage-detection-challenge-2019) | Challenge | Identify acute hemorrhage and its subtypes on head CT. Compare multilabel probability estimates. | Data descriptions and winning methods are available. |
| [RSNA 2025 · Intracranial aneurysms](https://www.rsna.org/artificial-intelligence/ai-image-challenge/intracranial-aneurysm-detection-ai-challenge) | Challenge | Detect aneurysms at 13 anatomical locations. Compare overall and site-specific detection. | The task description covers multiple modalities and reference annotations. |
| [RSNA 2023 · Abdominal trauma](https://www.rsna.org/artificial-intelligence/ai-image-challenge/abdominal-trauma-detection-ai-challenge) | Challenge | Identify organ injuries and grade their severity on abdominal CT. Count missed severe injuries separately. | The challenge site lists injury categories and grading criteria. |
| [VinDr-Mammo](https://physionet.org/content/vindr-mammo/1.0.0/) | Dataset | Assess lesion localization, breast density and BI-RADS classification against radiologists' annotations. | Accept the terms on PhysioNet to access the data. |
| [RSNA 2023 · Screening mammography](https://www.rsna.org/artificial-intelligence/ai-image-challenge/screening-mammography-breast-cancer-detection-ai-challenge) | Challenge | Combine multiple views of the same breast to predict cancer. Count detections and false positives per breast. | The challenge page describes the screening data and criteria for confirming cancer. |

<a id="msk"></a>

## Musculoskeletal imaging and bone age

Bone age errors are measured in months. Spine and joint studies often score individual vertebrae, spinal levels or structures.

| Name and source | Type | Task and comparison | Resources and access |
| --- | --- | --- | --- |
| [RSNA 2017 · Pediatric bone age](https://www.rsna.org/artificial-intelligence/ai-image-challenge/rsna-pediatric-bone-age-challenge-2017) | Challenge | Estimate bone age from hand radiographs and calculate absolute error in months against expert estimates. | The competition archive lists data sources and results. |
| [RSNA 2022 · Cervical spine fractures](https://www.rsna.org/artificial-intelligence/ai-image-challenge/cervical-spine-fractures-ai-detection-challenge-2022) | Challenge | Detect fractures at each cervical level from C1 to C7 and predict fracture status per patient. | The challenge page provides data and interpretation criteria. |
| [RSNA 2024 · Lumbar degeneration](https://www.rsna.org/artificial-intelligence/ai-image-challenge/lumbar-spine-degenerative-classification-ai-challenge) | Challenge | Grade spinal canal, foraminal and other stenoses by level and side on lumbar MRI. | The challenge page describes sequences and grading. |
| [MRNet](https://stanfordmlgroup.github.io/competitions/mrnet/) | Benchmark | Identify abnormal knee MRI scans, anterior cruciate ligament tears and meniscal tears. | Stanford provides task descriptions and a data request portal. |
| [RSNA 2026 · Knee MRI](https://www.rsna.org/artificial-intelligence/ai-image-challenge/knee-mri-ai-challenge) | Challenge | Assess multiple knee abnormalities separately and compare detection rates by finding. | The archive lists abnormality types and winning teams. |

<a id="special"></a>

## Ophthalmology, dermatology and dentistry

Reference standards vary even for a single disease. Skin diagnoses can be checked against pathology. Retinal findings can also be assessed by location and grade.

| Name and source | Type | Task and comparison | Resources and access |
| --- | --- | --- | --- |
| [IDRiD](https://ieee-dataport.org/open-access/indian-diabetic-retinopathy-image-dataset-idrid) | Dataset | Segment diabetic retinopathy lesions, grade disease and locate fundus landmarks. | IEEE DataPort provides materials by task. |
| [MIRAGE retinal imaging benchmark · npj Digital Medicine 2025](https://doi.org/10.1038/s41746-025-01852-3) | Benchmark | Compare classification and segmentation on optical coherence tomography and scanning laser ophthalmoscopy images. | [Evaluation code and data documentation](https://github.com/j-morano/MIRAGE) |
| [ERDES · Scientific Data 2026](https://doi.org/10.1038/s41597-026-07453-3) | Benchmark | Identify retinal detachment and macular involvement in ocular ultrasound videos. | [Video documentation and baselines](https://github.com/OSUPCVLab/ERDES) |
| [FairVision](https://github.com/Harvard-Ophthalmology-AI-Lab/FairVision) | Benchmark | Compare screening for glaucoma and other eye diseases. Check missed cases and false positives by demographic group. | The project defines labels. Data are licensed under CC BY-NC-ND 4.0. |
| [ISIC Challenge](https://challenge.isic-archive.com/) | Challenge | Past tasks cover lesion segmentation, classification and skin cancer screening from total-body photography. | [Data and annotations by year](https://challenge.isic-archive.com/data/). Images may recur across editions. |
| [Diverse Dermatology Images](https://ddi-dataset.github.io/) | Dataset | Compare detection of benign and malignant lesions across skin tones using histopathology as the reference. | Stanford provides terms of use and data descriptions. |
| [Fitzpatrick17k](https://github.com/mattgroh/fitzpatrick17k) | Dataset | Compare classification of skin conditions across Fitzpatrick skin types. | The repository provides an image index and manual skin typing. Images come from several atlases. |
| [3DTeethSeg 2022](https://github.com/abenhamadou/3DTeethSeg_MICCAI_Challenges) | Challenge | Separate adjacent teeth on 3D intraoral scans and check each tooth number. | Teeth3DS provides meshes, annotations and train/test splits. |
| [DOLCHID · Scientific Data 2026](https://doi.org/10.1038/s41597-026-07112-7) | Dataset | Classify odontogenic lesions in 262 paired cone-beam CT scans and histology slides, using postoperative pathology as the reference. | [Image and annotation access](https://github.com/ZimoHZM/DOLCHID) |
| [COde · Scientific Data 2026](https://doi.org/10.1038/s41597-026-07342-9) | Dataset | Generate dental examination reports from intraoral photographs, radiographs and visit records. | The [data card and preprocessing guide](https://github.com/zirak-ai/COde) link to the complete dataset. |

<a id="ultrasound"></a>

## Ultrasound measurements and obstetric imaging

Once anatomical landmarks have been located, clinical measurements such as angles and ejection fraction can be compared directly.

| Name and source | Type | Task and comparison | Resources and access |
| --- | --- | --- | --- |
| [EchoNet-Dynamic](https://echonet.github.io/dynamic/) | Benchmark | Outline the left ventricle on echocardiography videos and estimate ejection fraction. Calculate absolute error. | The project explains how to obtain videos, contours and baseline code. |
| [IUGC 2025 · Medical Image Analysis 2026](https://europepmc.org/article/MED/41604894) | Challenge | Locate the pubic symphysis and fetal head on intrapartum ultrasound and measure error in the angle of progression. | The paper describes multicenter image annotation and competition results. |
| [Cesarean scar defect segmentation · Scientific Data 2026](https://doi.org/10.1038/s41597-026-08213-z) | Dataset | Outline scar defects on transvaginal ultrasound and compare with pixel-level annotations. | Zenodo record 17789273 contains images and videos from 186 patients. |
| [Lumbar ultrasound acquisition · Scientific Data 2025](https://doi.org/10.1038/s41597-025-06047-9) | Dataset | Compare localization with robotic and handheld lumbar ultrasound against CT. | The paper describes paired examinations and registration for 63 participants. |

<a id="rt"></a>

## Radiotherapy planning

Compare boundaries and volumes for target delineation. For dose prediction, also compare the dose distributions delivered to tumors and organs at risk.

| Name and source | Type | Task and comparison | Resources and access |
| --- | --- | --- | --- |
| [OpenKBP](https://github.com/ababier/open-kbp) | Challenge | Predict 3D dose from head and neck CT and structure contours. Compare voxel errors and dose–volume metrics. | The repository provides training data documentation and scoring code. |
| [SegRap 2023 · Medical Image Analysis 2025](https://europepmc.org/article/MED/39756265) | Challenge | Segment gross nasopharyngeal tumors and organs at risk on noncontrast and contrast-enhanced CT. | [Challenge tasks and submission code](https://github.com/HiLab-git/SegRap2023) |
| [SegRap 2025 · Medical Image Analysis 2026](https://europepmc.org/article/MED/42114199) | Challenge | Evaluate delineation of gross tumor and nodal clinical target volumes in multicenter nasopharyngeal cancer data. | The [challenge page](https://hilab-git.github.io/SegRap2025_Challenge/) lists new tasks, data and scoring rules. |
| [LUND-PROBE · Scientific Data 2025](https://pmc.ncbi.nlm.nih.gov/articles/PMC11992069/) | Dataset | Compare automated plans with MRI, synthetic CT, target contours and dose distributions from prostate cancer patients. | [Data documentation and loading code for 432 patients](https://github.com/jamtheim/LUND-PROBE) |

<a id="surgery"></a>

## Surgical video, robotics and follow-up

Surgical phase labels cover intervals, while instrument labels can identify individual actions. For comparisons across surgeons, split training and test data by surgeon.

| Name and source | Type | Task and comparison | Resources and access |
| --- | --- | --- | --- |
| [Cholec80](https://camma.unistra.fr/datasets/) | Dataset | Identify surgical phases and visible instruments in laparoscopic cholecystectomy videos. Report results by phase. | See the CAMMA dataset catalog for application instructions. |
| [CholecT50](https://github.com/CAMMA-public/cholect50) | Benchmark | Recognize instrument, action and target jointly. Compare average precision for correctly identified triplets. | The project lists videos shared with Cholec80 and annotation versions. |
| [Endoscapes](https://github.com/CAMMA-public/Endoscapes) | Dataset | Use instrument and anatomy segmentation to assess whether the critical view of safety is achieved during cholecystectomy. | Subsets with different annotation densities and baselines are available. |
| [SAGES Critical View of Safety · Medical Image Analysis 2026](https://europepmc.org/article/MED/43111142) | Challenge | Evaluate recognition of each safety criterion against expert readings of 1,000 surgical videos. | The paper describes multi-institutional consensus annotations and competition results. |
| [Cataract-LMM · Scientific Data 2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC13473647/) | Benchmark | Identify phases, segment instruments, track interactions and assess skill in cataract surgery videos. | [Videos and annotations](https://huggingface.co/datasets/mjahmadi/Cataract-LMM) · [Evaluation code](https://github.com/MJAHMADEE/Cataract-LMM) |
| [JIGSAWS](https://cirl.lcsr.jhu.edu/research/hmm/datasets/jigsaws_release/) | Dataset | Use robot trajectories and surgical video to segment gestures during suturing, knot tying and related tasks and assess proficiency. | Johns Hopkins provides downloads and evaluation protocols. |
| [SurgRIPE · Medical Image Analysis 2025](https://europepmc.org/article/MED/40541088) | Challenge | Estimate the position and orientation of robotic surgical instruments from images and measure pose error. | The paper describes reference poses, occlusion and competition results. |
| [SurRoL](https://github.com/linhongbin-ws/SurRoL) | Benchmark | Compare success rates for grasping, transfer and other simulated robotic surgery tasks. | Simulation environments and reinforcement learning baselines are available. |
| [SurgWound-Bench · npj Digital Medicine 2026](https://doi.org/10.1038/s41746-026-02791-3) | Benchmark | Assess postoperative wound features against annotations by three surgeons on 686 photographs. | [SurgWound dataset](https://huggingface.co/datasets/xuxuxuxuxu/SurgWound) |

<a id="ehr"></a>

## Electronic health records, intensive care and prognosis

Specify when observation stops and how far ahead the model predicts. In sepsis prediction, the timing of an alert affects the score.

| Name and source | Type | Task and comparison | Resources and access |
| --- | --- | --- | --- |
| [MIMIC-III Benchmarks](https://github.com/YerevaNN/mimic3-benchmarks) | Benchmark | Predict in-hospital death, deterioration, length of stay and clinical phenotypes from ICU records. | The repository provides code for constructing all four tasks. Source records require authorization. |
| [EHRSHOT · NeurIPS 2023](https://github.com/som-shahlab/ehrshot-benchmark) | Benchmark | Compare few-shot learning on 15 tasks using longitudinal records from 6,739 patients. | The project links to Redivis and lists separate terms for vocabularies and records. |
| [HiRID-ICU-Benchmark](https://github.com/ratschlab/HIRID-ICU-Benchmark) | Benchmark | Predict circulatory or respiratory failure and urine output from high-resolution monitoring data. | Obtain source records under HiRID terms. The repository defines the tasks. |
| [Yet Another ICU Benchmark](https://github.com/rvandewater/YAIB) | Benchmark | Compare predictions across US, Swiss and Dutch intensive care databases under common task definitions. | Apply separately for MIMIC, eICU, HiRID and AUMCdb. |
| [PhysioNet 2012 · In-hospital mortality](https://physionet.org/content/challenge-2012/1.0.0/) | Challenge | Predict in-hospital death from the first 48 hours after ICU admission. Compare classification and risk calibration. | Cases, outcomes and scoring code are available. |
| [WiDS Datathon 2020](https://physionet.org/content/widsdatathon2020/1.0.0/) | Challenge | Predict in-hospital death from the first ICU day and compare discrimination across hospitals. | Accept the terms on PhysioNet to obtain the data. |
| [PhysioNet 2019 · Early sepsis warning](https://physionet.org/content/challenge-2019/1.0.0/) | Challenge | Predict sepsis hourly. Score early, late, missed and false alerts according to timing. | Training data and utility scoring software are downloadable. |
| [PhysioNet 2023 · Outcomes after cardiac arrest](https://moody-challenge.physionet.org/2023/) | Challenge | Combine EEG and clinical data to predict neurological outcomes. Compare sensitivity at false positive rates up to 5%. | Training materials, evaluation code and hospital-specific threshold guidance are available. |
| [pycox survival analysis](https://github.com/havakv/pycox) | Benchmark | Compare survival probabilities on censored follow-up data using time-dependent concordance and Brier scores. | The project lists real cohorts such as SUPPORT and METABRIC separately from simulated data. |

<a id="signal"></a>

## ECG, heart sounds and bedside monitoring

Count heartbeat detections per beat, classify rhythm per recording and evaluate alarms per event.

| Name and source | Type | Task and comparison | Resources and access |
| --- | --- | --- | --- |
| [MIT-BIH Noise Stress Test Database](https://physionet.org/content/nstdb/1.0.0/) | Dataset | Measure how baseline wander, muscle artifact and electrode motion affect ECG detection. Compare missed and false beats across signal-to-noise ratios. | PhysioNet supplies noise and noisy ECG recordings. See also the [original arrhythmia database](https://physionet.org/content/mitdb/1.0.0/). |
| [PhysioNet/CinC 2011](https://physionet.org/content/challenge-2011/1.0.0/) | Challenge | Decide whether a mobile 12-lead ECG needs repeating. Report false rejection of adequate recordings and false acceptance of poor recordings separately. | The challenge site provides ECGs and quality criteria. |
| [PhysioNet/CinC 2015](https://physionet.org/content/challenge-2015/1.0.0/) | Challenge | Assess ICU arrhythmia alarms using ECG, arterial pressure or photoplethysmography. Check how many true alarms are lost when false alarms are suppressed. | The site provides multichannel recordings, scoring guidelines and some participant code. |
| [BenchECG · npj Digital Medicine 2026](https://doi.org/10.1038/s41746-026-03196-y) | Benchmark | Evaluate ECG foundation models on eight datasets and ten task types. Compare results across signals and patient populations. | [Evaluation code](https://github.com/dlaskalab/bench-xecg). Obtain recordings under each provider's terms. |
| [Beyond the lab · Brain Informatics 2025](https://link.springer.com/article/10.1186/s40708-025-00290-x) | Study | 24 participants wore Emotiv EPOC X, Muse S and Mindtooth Touch in turn while watching videos, multitasking and driving in a simulator. Compare EEG artifacts, power spectral density stability and mental workload estimates. | Request raw data from the corresponding author. |
| [PhysioNet 2013 · Fetal ECG](https://physionet.org/content/challenge-2013/1.0.0/) | Challenge | Estimate fetal heart rate and beat intervals from maternal abdominal recordings and check timing errors. | Multichannel signals and reference annotations are available. |
| [PhysioNet 2014 · Multichannel heartbeat detection](https://physionet.org/content/challenge-2014/1.0.0/) | Challenge | Locate heartbeats using ECG and other monitoring waveforms. Compare sensitivity and positive predictive value. | Signals, annotations and scoring instructions are available. |
| [PhysioNet 2016 · Heart sound classification](https://physionet.org/content/challenge-2016/1.0.0/) | Challenge | Distinguish normal from abnormal heart sounds across noise levels and recording environments. | Training data and reference classification code are available. |
| [PhysioNet 2017 · Atrial fibrillation](https://physionet.org/content/challenge-2017/1.0.0/) | Challenge | Classify short single-lead ECGs as atrial fibrillation, normal rhythm, other rhythm or noise. | The challenge site provides labels and F1 scoring rules. |
| [PhysioNet 2021 · Reduced-lead ECG](https://moody-challenge.physionet.org/2021/) | Challenge | Compare 12-lead and reduced-lead diagnoses with weights reflecting clinical similarity between diagnoses. | Lead combinations, training data and evaluation code are available. |
| [PhysioNet 2022 · Heart murmurs](https://moody-challenge.physionet.org/2022/) | Challenge | Combine heart sounds from multiple auscultation sites to predict murmurs and clinical outcomes. Compare accuracy and referral costs separately. | Training data and scoring software cover both tasks. |
| [PhysioNet 2024 · Paper ECGs](https://moody-challenge.physionet.org/2024/) | Challenge | Recover waveforms from ECG images and interpret them. Score digitization by signal-to-noise ratio and classification by macro F1. | Examples cover image generation, waveform reconstruction and classification. |
| [PhysioNet 2025 · Chagas disease screening](https://moody-challenge.physionet.org/2025/) | Challenge | Rank patients by ECG-derived risk. What fraction of all confirmed cases falls in the highest-risk 5%? | The challenge page describes training sources and test scoring. |
| [BIDMC PPG and Respiration](https://physionet.org/content/bidmc/1.0.0/) | Dataset | Estimate respiratory rate from pulse waveforms and compare with manually annotated breath times. | PhysioNet provides synchronized signals and annotations from two reviewers. |

<a id="neuro"></a>

## Sleep, neurology and brain–computer interfaces

Sleep stages are scored in short windows. Seizures are counted as events. For long recordings, also report false alarms per hour.

| Name and source | Type | Task and comparison | Resources and access |
| --- | --- | --- | --- |
| [Sleep-EDF Expanded](https://physionet.org/content/sleep-edfx/1.0.0/) | Dataset | Compare stage-specific F1 and agreement for EEG classification against manual sleep scoring. | PhysioNet provides polysomnography recordings and sleep stage files. |
| [Apnea-ECG](https://physionet.org/content/apnea-ecg/1.0.0/) | Benchmark | Detect sleep apnea on overnight ECG. Compare minute-level and whole-night results separately. | Minute-level labels and some respiratory signals are available. |
| [PhysioNet 2018 · Sleep arousals](https://physionet.org/content/challenge-2018/1.0.0/) | Challenge | Locate arousals unrelated to apnea during sleep. Compare area under the precision–recall curve. | Polysomnograms and scoring code are available. |
| [Sleep staging in chronic insomnia · J Sleep Res 2025](https://pmc.ncbi.nlm.nih.gov/articles/PMC12592834/) | Study | Compare confusion matrices and F1 for five automated sleep staging methods against polysomnography from 904 patients. | Request patient data from the corresponding author. |
| [PhysioNet 2026 · Cognitive impairment screening](https://moody-challenge.physionet.org/2026/) | Challenge | Screen for cognitive impairment during sleep studies and measure discrimination among similarly aged participants. | The official site defines age-conditioned AUC and testing procedures. |
| [CHB-MIT](https://physionet.org/content/chbmit/1.0.0/) | Dataset | Detect seizures on pediatric scalp EEG. Check detection rate, onset timing error and false alarm counts. | PhysioNet publishes recordings and seizure onset and end times. |
| [EEG Motor Movement/Imagery](https://physionet.org/content/eegmmidb/1.0.0/) | Dataset | Distinguish actual and imagined movement from EEG and compare within- and across-participant classification. | PhysioNet provides task descriptions and event markers. |
| [BCI Competition IV](https://www.bbci.de/competition/iv/) | Challenge | Compare neural decoding by task, including motor imagery classification and continuous movement estimation. | Each subchallenge provides data, results and scoring criteria. |
| [MOABB](https://github.com/NeuroTechX/moabb) | Benchmark | Compare brain–computer interface algorithms under a common protocol. Report results across participants and across recording sessions separately. | The documentation lists licenses and downloads by dataset. |
| [Neural Latents Benchmark](https://github.com/neurallatents/nlb_tools) | Benchmark | Infer activity of held-out neurons and predict future activity from population recordings. Compare predictive likelihoods. | nlb_tools supports data loading and local evaluation. |
| [FALCON](https://github.com/snel-repo/falcon-challenge) | Challenge | Assess neural decoder stability across days by comparing performance on new and previously seen sessions. | The project provides decoder submission and scoring code. |
| [TADPOLE](https://github.com/noxtoby/TADPOLE) | Challenge | Predict changes in Alzheimer's disease diagnosis, cognitive scores and ventricular volume over time. | Obtain code and [ADNI follow-up data](https://adni.loni.usc.edu/) separately. The latter requires an application. |

<a id="mental"></a>

## Mental health and cognition

Audio, transcripts and scale scores may come from repeated interviews with one participant. Retain interview dates for longitudinal comparisons.

| Name and source | Type | Task and comparison | Resources and access |
| --- | --- | --- | --- |
| [DAIC-WOZ](https://dcapswoz.ict.usc.edu/) | Dataset | Estimate depression severity from interview audio, transcripts and facial features. Compare estimates with rating scale scores. | Apply to the maintainers. The extended edition is listed separately. |
| [ADReSS 2020](https://talkbank.org/dementia/ADReSS-2020/) | Challenge | Detect cognitive impairment and estimate Mini-Mental State Examination scores from spontaneous speech. | DementiaBank provides application instructions and participant splits. |
| [CLEF eRisk](https://erisk.irlab.org/) | Challenge | Read online posts chronologically and compare risk detection accuracy with time to detection. | Consult each edition for access agreements and evaluation methods. |
| [Voice diaries and depression symptoms · npj Digital Medicine 2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC12996298/) | Study | Compare linguistic and acoustic features against Beck Depression Inventory scores using 3,151 weekly diaries from 284 German speakers. | Raw audio and transcripts are private. Request de-identified features and code from the corresponding author and sign an agreement. |
| [WESAD](https://archive.ics.uci.edu/dataset/465/wesad+wearable+stress+and+affect+detection) | Dataset | Combine chest and wrist sensor data to distinguish experimentally induced stress, amusement and baseline states. | UCI provides sensor recordings, experimental periods and labels. |

<a id="rehab"></a>

## Rehabilitation, motor function and falls

Freezing episodes, heel strikes and falls over years each have a different time scale. Check the age and conditions of participants when choosing gait data.

| Name and source | Type | Task and comparison | Resources and access |
| --- | --- | --- | --- |
| [Daphnet Freezing of Gait](https://archive.ics.uci.edu/dataset/245/daphnet+freezing+of+gait) | Dataset | Detect freezing of gait in Parkinson's disease using wearable accelerometers. Compare detection rate and delay. | UCI provides sensor positions, raw signals and event labels. |
| [Gait in Parkinson’s Disease](https://physionet.org/content/gaitpdb/1.0.0/) | Dataset | Compare step timing, bilateral symmetry and gait variability using vertical ground reaction forces under the feet. | PhysioNet provides data on patients, controls and clinical characteristics. |
| [Parkinsons Telemonitoring](https://archive.ics.uci.edu/dataset/189/parkinsons+telemonitoring) | Dataset | Estimate motor and total Parkinson's disease rating scores from home recordings. Calculate per-participant error. | UCI provides repeated voice measurements with corresponding scores. |
| [Gait and falls in older Southeast Asian adults · Scientific Data 2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC13139479/) | Dataset | Assess how well gait measures predict falls using a fast 10-meter walk and five years of fall records from 100 older adults. | [Nanyang Technological University data archive](https://doi.org/10.21979/N9/3Z2N2Z), CC BY 4.0. |
| [Gait event detection across terrains · IEEE Trans Neural Syst Rehabil Eng 2025](https://europepmc.org/article/MED/40768473) | Study | Locate gait events using inertial sensors and compare detection and timing errors across terrain types. | The paper describes algorithms and reference measurements. |
| [SDALLE · Scientific Reports 2026](https://doi.org/10.1038/s41598-026-64847-4) | Dataset | Combine EMG and inertial signals to distinguish walking, jogging and climbing or descending stairs. Compare within-participant classifications. | The paper lists sources for SDALLE and ENABL3S. |
| [3D musculoskeletal gait simulation · PLOS Computational Biology 2025](https://doi.org/10.1371/journal.pcbi.1012713) | Study | Test simulations against measured gait mechanics, muscle activity and metabolic power under different walking conditions. | [Simulation conditions and comparison code](https://github.com/MaartenAfschrift/PredSim_gait_conditions) |
| [Learn to Move 2019](https://github.com/stanfordnmbl/osim-rl) | Challenge | Control walking in a musculoskeletal simulation. Compare speed and direction tracking errors and the cost of muscle effort. | The OpenSim environment and challenge code are available. |

<a id="activity"></a>

## Daily activity, nutrition and blood glucose

Activity recognition uses human observations as a reference. Dietary estimates can be checked against weighed portions. For glucose studies, specify how continuous measurements align with meals.

| Name and source | Type | Task and comparison | Resources and access |
| --- | --- | --- | --- |
| [UCI HAR](https://archive.ics.uci.edu/dataset/240/human+activity+recognition+using+smartphones) | Dataset | Identify six postures and activities from waist-mounted smartphone sensors. Compare classifiers on predefined participant splits. | Raw signals, extracted features and train/test sets are available. |
| [PAMAP2](https://archive.ics.uci.edu/dataset/231/pamap2+physical+activity+monitoring) | Dataset | Identify activities from heart rate and inertial signals recorded at different body sites. Compare sensor placements. | UCI provides activity protocols and time-aligned labels. |
| [MHEALTH](https://archive.ics.uci.edu/dataset/319/mhealth+dataset) | Dataset | Recognize daily activities from movement signals and measure the change when ECG channels are added. | UCI provides multisite recordings and activity codes. |
| [OPPORTUNITY](https://archive.ics.uci.edu/dataset/226/opportunity+activity+recognition) | Dataset | Detect walking, posture and gestures in continuous daily activity recordings. Compare recognition at different time scales. | UCI provides annotations for environmental and wearable sensors. |
| [Nutrition5k](https://github.com/google-research-datasets/Nutrition5k) | Benchmark | Estimate calories, food mass and macronutrients from meal videos or depth images. Compare with weighed portions. | The repository provides images, ingredient lists and evaluation code. |
| [BIG IDEAs Lab](https://physionet.org/content/big-ideas-glycemic-wearable/1.1.3/) | Dataset | Compare postprandial glucose changes using dietary logs, wrist sensor signals and continuous glucose readings. | PhysioNet provides timestamped wearable data and food diaries. |
| [simglucose](https://github.com/jxx123/simglucose) | Benchmark | Compare glucose control algorithms in virtual patients with type 1 diabetes. Measure time in range and time in hypoglycemia. | Simulated patients, scenarios and analysis code are available. |

<a id="public"></a>

## Public health and demand for care

Admission counts for the same place and week may be revised repeatedly. To reproduce a forecast, use data available on the day of the forecast and preserve its time horizon.

| Name and source | Type | Task and comparison | Resources and access |
| --- | --- | --- | --- |
| [CDC FluSight](https://github.com/cdcepi/FluSight-forecast-hub) | Challenge | Forecast weekly influenza admissions and the share of emergency visits due to influenza. Compare interval scores by forecast horizon. | Seasonal records include predictions, targets and submission times. |
| [CDC RSV Forecast Hub](https://github.com/CDCgov/rsv-forecast-hub) | Challenge | Predict hospital admissions and the proportion of emergency visits due to respiratory syncytial virus. Compare forecast calibration. | The project provides weekly records, geographic definitions and data versions. |
| [Flu MetroCast](https://github.com/reichlab/flu-metrocast) | Challenge | Forecast demand for influenza care by health service area. Compare error distributions across areas. | See each season's targets, geographic boundaries and observations. |
| [US COVID-19 Forecast Hub](https://github.com/reichlab/covid19-forecast-hub) | Dataset | Match each team's real-time probabilistic forecasts to subsequent observations. Compare individual models and ensembles. | The original repository archives submissions through 2024 and links to the successor project. |
| [DengAI](https://www.drivendata.org/competitions/44/dengai-predicting-disease-spread/page/80/) | Challenge | Predict weekly dengue cases in two cities from weather and environmental data. Compare mean absolute error. | DrivenData provides historical observations and training labels. |
| [Flu Shot Learning](https://www.drivendata.org/competitions/66/flu-shot-learning/) | Challenge | Use health surveys to estimate probabilities of H1N1 and seasonal influenza vaccination separately. Compare the two AUCs. | Obtain survey data from DrivenData under competition rules. |

<a id="environment"></a>

## Environmental exposure, drinking water and food safety

Ground stations and inspections provide reference measurements for remote sensing and risk rankings. Holding out entire locations tests whether results generalize to other communities.

| Name and source | Type | Task and comparison | Resources and access |
| --- | --- | --- | --- |
| [NASA Airathon](https://github.com/DRIVENDATAorg/nasa-airathon) | Challenge | Estimate daily surface PM₂.₅ and nitrogen dioxide concentrations from remote sensing and geographic data. Compare with ground observations. | Organizers released winning code for both tracks. |
| [Beijing Multi-Site Air Quality](https://archive.ics.uci.edu/dataset/501/beijing+multi+site+air+quality+data) | Dataset | Compare pollutant forecasts or imputed missing values with hourly station measurements. | UCI provides pollutant, weather and station records. |
| [Tick Tick Bloom](https://github.com/drivendataorg/tick-tick-bloom) | Challenge | Estimate harmful algal bloom severity in inland waters from satellite imagery and check against field sampling grades. | Organizers publish data descriptions and winning solutions. |
| [Pump it Up](https://www.drivendata.org/competitions/7/pump-it-up-data-mining-the-water-table/) | Challenge | Use location, infrastructure and maintenance records to predict whether Tanzanian water points work or need repair. | DrivenData provides facility inventories, operating status and scoring rules. |
| [Chicago food inspections](https://github.com/Chicago/food-inspections-evaluation) | Study | Compare inspection histories to estimate how many days earlier risk-based scheduling detects serious violations. | The city publishes historical evaluations, data and analysis code. |

<a id="evidence"></a>

## Systematic reviews and evidence-based medicine

Screening studies track both missed eligible papers and the number of abstracts reviewers must read to achieve a given recall.

| Name and source | Type | Task and comparison | Resources and access |
| --- | --- | --- | --- |
| [SYNERGY](https://github.com/asreview/synergy-dataset) | Dataset | Use the final set of studies included in systematic reviews to compare manual reading workloads under different screening orders. | The repository documents versions and fields for SYNERGY and SYNERGY+. |
| [EBM-NLP](https://github.com/bwallace/EBM-NLP) | Dataset | Mark populations, interventions and outcomes in randomized trial abstracts and verify text boundaries. | The public corpus distinguishes crowdsourced and expert annotations. |
| [Evidence Inference](https://github.com/jayded/evidence-inference) | Benchmark | Determine whether an intervention improves or worsens a specified outcome relative to a control, or shows no difference. Locate the supporting text. | The project provides trial reports, questions and annotations. |
| [MSLR 2022](https://github.com/allenai/mslr-shared-task) | Challenge | Synthesize conclusions across clinical studies and compare the stated direction of effects and description of evidence. | The shared task provides two datasets and baseline code. |
| [SciFact](https://github.com/allenai/scifact) | Benchmark | Retrieve relevant abstracts, decide whether they support or refute a claim and select evidence sentences. | The corpus, expert annotations and evaluation code are available. |
| [BioASQ](https://www.bioasq.org/participate/challenges) | Challenge | Compare medical indexing, evidence retrieval and biomedical QA by track. | Training questions, test batches and results are archived by edition. |

<a id="coding"></a>

## Medical terminology, coding and text annotation

Terminology normalization assigns a concept to each disease mention. Record-level coding assigns a set of codes to an entire encounter.

| Name and source | Type | Task and comparison | Resources and access |
| --- | --- | --- | --- |
| [BLURB](https://microsoft.github.io/BLURB/) | Benchmark | Compare medical entity recognition, relation extraction, text classification and QA on a common task suite. | The leaderboard lists subtasks and data sources. |
| [NCBI Disease Corpus](https://www.ncbi.nlm.nih.gov/research/bionlp/Data/disease/) | Dataset | Identify disease names in abstracts and map them to standard concepts. Check boundaries and concept identifiers separately. | The US National Library of Medicine provides the corpus and fixed splits. |
| [MedMentions](https://github.com/chanzuckerberg/MedMentions) | Dataset | Recognize medical concepts in PubMed abstracts and link them to UMLS. Compare entity-level F1. | The repository distinguishes the full set from the ST21pv subset. |
| [i2b2 / n2c2](https://n2c2.dbmi.hms.harvard.edu/data-sets) | Challenge | Compare clinical concept extraction, relation classification, coreference resolution and de-identification across editions. | Request materials by task through Harvard's project site. |
| [ShARe/CLEF eHealth 2013](https://physionet.org/content/shareclefehealth2013/1.0/) | Challenge | Identify and normalize disease names and expand clinical abbreviations in patient records. | PhysioNet credentials give access to the clinical annotations for tasks 1 and 2. |
| [SNOMED CT Entity Linking](https://physionet.org/content/snomed-ct-entity-challenge/1.2.1/) | Challenge | Link spans of discharge summaries to SNOMED CT and compare both concepts and text spans. | PhysioNet credentials are required. See also the [winning methods](https://github.com/DrivenDataorg/snomed-ct-entity-linking). |
| [CAML · MIMIC coding](https://github.com/jamesmullenbach/caml-mimic) | Benchmark | Predict ICD codes from discharge summaries. Report macro and micro F1 separately for all codes and frequent codes. | Code is public. Obtain the appropriate MIMIC version under its data agreement. |

<a id="privacy"></a>

## Multicenter collaboration and health data sharing

Retain hospital identifiers for cross-site comparisons. For synthetic data, check how well rare cases and small groups remain represented.

| Name and source | Type | Task and comparison | Resources and access |
| --- | --- | --- | --- |
| [FLamby](https://github.com/owkin/FLamby) | Benchmark | Compare local, centralized and federated training on medical datasets partitioned by institution. | The project provides download conditions and evaluation scripts for each subset. |
| [MedPerf](https://github.com/mlcommons/medperf) | Platform | Run the same models and scoring code locally at each institution to compare performance across sites. | The platform supplies evaluation definitions and instructions. Participating institutions retain the source data. |
| [PRO-GENE-GEN · Genome Biology 2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC13756914/) | Benchmark | Compare downstream predictions, preservation of biological differences and privacy risks in synthetic transcriptomes. | [Study code and results](https://github.com/MarieOestreich/PRO-GENE-GEN) |
| [Synthcity](https://github.com/vanderschaarlab/synthcity) | Platform | Compare statistical fidelity, predictive utility and privacy measures for synthetic survival data and medical time series. | Evaluation code and examples are available. Each real cohort has its own terms. |

<a id="device"></a>

## Medical device design and validation

Open Knee(s) supplies anatomical and experimental data for building models. The Knee Loads challenge provides implant sensor measurements for testing predicted joint loads.

| Name and source | Type | Task and comparison | Resources and access |
| --- | --- | --- | --- |
| [FDA medical device flow models · ASAIO Journal 2017](https://doi.org/10.1097/MAT.0000000000000499) | Benchmark | Compare teams' computational fluid dynamics simulations of a standard nozzle and centrifugal blood pump. Check error against measured velocity, pressure and hemolysis. | [Abstract](https://pubmed.ncbi.nlm.nih.gov/28114192/) · [Multilaboratory velocimetry study](https://doi.org/10.1115/1.4003440) and [hemolysis experiments](https://doi.org/10.1111/aor.12368). A central download for raw data remains unverified. |
| [Open Knee(s) · Annals of Biomedical Engineering 2023](https://doi.org/10.1007/s10439-022-03074-0) | Dataset | Pair finite element knee models with experiments on the same specimens to compare motion and deformation under different loads. | [SimTK model collection](https://simtk.org/projects/openknee). Download terms vary by file. |
| [Grand Challenge to Predict In Vivo Knee Loads · JOR 2012](https://doi.org/10.1002/jor.22023) | Challenge | Estimate medial and lateral knee contact forces from gait, ground reaction forces and EMG. Compare with implanted sensor readings. | [Abstract](https://pubmed.ncbi.nlm.nih.gov/22161745/) · [Data and models from past competitions](https://simtk.org/projects/kneeloads) |
| [NinaPro · Scientific Data 2014](https://www.nature.com/articles/sdata201453) | Dataset | Recognize hand movements from surface EMG to study control of myoelectric prostheses. Report within-participant repetitions and cross-participant tests separately. | [Subsets and download conditions](https://ninapro.hevs.ch/). Participants and sensor configurations vary by subset. |
| [MyoChallenge 2024 · NeurIPS 2025](https://neurips.cc/virtual/2025/poster/121866) | Challenge | The upper-limb task simulates object transfers between a human hand and a prosthesis. The lower-limb task simulates walking with a prosthesis over varied terrain. | [Tasks and environments](https://sites.google.com/view/myosuite/myochallenge/myochallenge-2024) · [MyoSuite](https://github.com/MyoHub/myosuite) |
| [stEVE · Computers in Biology and Medicine 2025](https://doi.org/10.1016/j.compbiomed.2025.110844) | Benchmark | Evaluate robotic endovascular navigation. Compare success for guidewire-only navigation, aortic arch variants and coordination of two instruments. | [Abstract](https://pubmed.ncbi.nlm.nih.gov/40815997/) · [Simulator](https://github.com/lkarstensen/stEVE) · [Three benchmark environments](https://github.com/lkarstensen/stEVE_bench) |

<a id="circuit"></a>

## Analog circuits and printed circuit board design

The following three general electronics benchmarks are relevant to amplifier design, power supplies and board layout for portable ECG devices.

| Name and source | Type | Task and comparison | Resources and access |
| --- | --- | --- | --- |
| [AnalogGym · ICCAD 2024](https://doi.org/10.1145/3676536.3697117) | Benchmark | 30 analog circuit topologies including sensor front ends, amplifiers, voltage references, low-dropout regulators and phase-locked loops. | [Circuits and simulation scripts](https://github.com/CODA-Team/AnalogGym). Some amplifiers and regulators support open-source simulators. Compare power, gain and bandwidth under the same fabrication conditions. |
| [AICircuit · NeurIPS 2024 Machine Learning and the Physical Sciences Workshop](https://github.com/AvestimehrResearchGroup/AICircuit) | Benchmark | Compare predicted circuit performance with parameters and simulation results for analog and radio-frequency circuits. | Useful for studying amplification and wireless communication in wearable sensors. Specify topology and process conditions. |
| [PCB-Bench · ICLR 2026](https://iclr.cc/virtual/2026/poster/10009621) | Benchmark | Assess understanding of component placement, routing and design rules using text questions, board images and complete project files. | [Questions and evaluation code](https://github.com/digailab/PCB-Bench) test recognition of component functions in schematics and tracing of signal paths on boards. |

## Scope

Entries are distinguished by task and reference material. Editions of a challenge are grouped when only the year changes. Studies that share examples but evaluate different tasks are listed separately, as with Cholec80 and CholecT50. The last section retains three general electronics benchmarks relevant to medical sensor design. Each table lists access details in its final column. For clinical AI datasets, see the [clinical dataset index](DATASETS.md).
