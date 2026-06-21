# 🎓 UOW 2026 Final Year Project (FYP) Evaluation Workspace

[![Evaluator - GitHub Copilot](https://img.shields.io/badge/Evaluator-GitHub_Copilot-blue.svg?logo=github)](https://github.com/features/copilot)
[![Specialization - Software Engineering](https://img.shields.io/badge/Specialization-Software_Engineering_%28SE%29-brightgreen)](#)
[![Specialization - Intelligent Computing](https://img.shields.io/badge/Specialization-Intelligent_Computing_%28IC%29-orange)](#)
[![Graded Count](https://img.shields.io/badge/Projects_Graded-20%20%2F%2020-success)](#)
[![Academic Year](https://img.shields.io/badge/Academic_Year-2026-blue)](#)

Welcome to the automated and audited academic workspace for the evaluation of the University of Wollongong (UOW) 2026 Final Year Software Engineering and Intelligent Computing Project Pitches and Essays.

This repository serves as a centralized, transparent platform containing structured student essays, peerless evaluation criteria, graded outcome matrixes, and reusable, automated scoring workflow guidelines.

---

## 📂 Repository Architecture

The workspace is structured cleanly as a partitioned, production-ready framework separating individual raw submissions from aggregate grading systems:

```
.
├── uow2026/                             # Core Academic Assets Directory
│   ├── 01_CHANG_HONGQIAN.md             # Student Essay 01 (with integrated custom Abstract)
│   ├── 02_DENG_QINWEN.md                # Student Essay 02 (with integrated custom Abstract)
│   ├── ...                              
│   ├── 20_WANG_JIARUI.md                # Student Essay 20 (with integrated custom Abstract)
│   ├── CopilotScore.MD                  # Central Graded Matrix (9 categories & remarks)
│   ├── ScoringCriteria.MD               # Complete Evaluation Rubric Matrice
│   ├── ScoringInstructions.md           # Reusable instructions for automated scoring
│   ├── Topics.MD                        # Master list of student project title definitions
│   └── Judging Rubrics for Industry...  # Spreadsheet for human panel review backups
└── README.md                            # Main Workspace Guide & Analytics Report (this file)
```

---

## 📈 Evaluation & cohort Performance Analysis

Our evaluation pipeline has run complete multi-dimensional assessments on all **20 entries** across **2 specializations**. The cohort's numerical statistics are summary-logged below:

### 📊 Cohort Summary Metrics

| Dimension | Specialization Overall | Software Engineering (SE) | Intelligent Computing (IC) |
| :--- | :---: | :---: | :---: |
| **Number of Submissions** | 20 | 12 | 8 |
| **Highest Score** | **74.00 (/90)** | **74.00 (/90)** (`DI, WEICHEN`) | **74.00 (/90)** (`GOU, YUHAN`) |
| **Lowest Score** | **46.00 (/90)** | **46.00 (/90)** (`DONG, ZHEKUN`) | **56.00 (/90)** (`CHEN, YU`) |
| **Cohort Average** | **$62.75$** | **$60.42$** | **$66.25$** |

### 🔍 Analytical Distribution Matrix
The performance shows that **Intelligent Computing (IC)** projects achieved a higher specialization average score ($66.25$ vs $60.42$). This is mainly driven by more pronounced technical scoring in *Innovativeness* and *Innovation and Creativity* due to custom training (e.g. MobileNet, Knn, Deepface, Local Binary Patterns, NLP and Multi-agent dual-models), whereas **Software Engineering (SE)** files demonstrated top benchmarks in *Practicality*, *Solution Architecture*, and *Access Security (RBAC/JWT)*.

```mermaid
gantt
    title UOW 2026 FYP Score Distribution Bands
    dateFormat  X
    axisFormat %s
    section High Performers (70-74)
    DI, WEICHEN : active, 0, 74
    GOU, YUHAN  : active, 0, 74
    LUO, LIUJIA : active, 0, 71
    CHANG, HONGQIAN : active, 0, 71
    WANG, JIARUI : active, 0, 70
    section Solid Profiles (60-69)
    DENG, QINWEN : 0, 69
    HAN, YUXUAN : 0, 68
    REN, SHUOBING : 0, 68
    FENG, ZIYAO : 0, 65
    CHEN, ZE : 0, 64
    HE, RUIJIE : 0, 60
    section Baseline (46-59)
    WANG, HONGHAO : 0, 59
    LI_WENWEI : 0, 58
    GUO, XINYUE : 0, 58
    ZHANG, MENGLEI : 0, 58
    LIU, YE : 0, 57
    CHEN, YU : 0, 56
    LI_ZHE : 0, 55
    LI, JIACHENG : 0, 54
    DONG, ZHEKUN : 0, 46
```

---

## 📝 Integrated Project Abstracts

Every student's submission file within the [uow2026](uow2026) folder has been compiled with a top-level **Academic Abstract** detailing:
* **The Core Problem Target:** Manual process vulnerabilities, spreadsheet discrepancies, resource delays, and choice paralysis.
* **The Solution Architecture:** System layers, state transitions, web interfaces, and backend framework choices.
* **Primary Innovations:** Embedded diagnostics, real-time sync loops, automated reorder thresholds, and risk engines.
* **Deployment Realism:** SDG alignments, MVPs ready for pre-commercialization, and lightweight hardware setups.

To read individual abstractions, visit any specific student file under the [uow2026](uow2026) directory, such as [uow2026/01_CHANG_HONGQIAN.md](uow2026/01_CHANG_HONGQIAN.md#abstract) or [uow2026/15_GOU_YUHAN.md](uow2026/15_GOU_YUHAN.md#abstract).

---

## 📏 Scoring Framework & Assessment Rubric

Individual projects are scored based on the Master Rubric inside [uow2026/ScoringCriteria.MD](uow2026/ScoringCriteria.MD). Grades are assigned on a 10-point scale across 9 criteria categories:

```
Score = (Problem Statement) + (Solution) + (Innovativeness) + (Impacts & Benefits) 
        + (Practicality) + (Content & Clarity) + (Presentation) + (Creativity) + (Entrepreneurship)
```

$$\text{Final Grade} \in [9, 90]$$

Detailed, audited evaluations and category-by-category score rationales are archived in [uow2026/CopilotScore.MD](uow2026/CopilotScore.MD).

---

## 🚀 Future Reusability & Runbook

For guidelines on how to run future evaluation sessions, execute syntax validations, compute cumulative scores, and write remarks, please consult [uow2026/ScoringInstructions.md](uow2026/ScoringInstructions.md).

For additional project titles, metadata indexes, and definitions, look at [uow2026/Topics.MD](uow2026/Topics.MD).
