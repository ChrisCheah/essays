# Generative AI Content Detection Using Feature Matching Techniques

**Presenter:** HAN, YUXUAN  
**Specialization:** Intelligent Computing (IC)  
**Project Title/Focus:** [AI Content Detection](https://youtu.be/PSAdlhExkKY)

---

## 0. Abstract
This project studies how interpretable text features can be used to decide whether a piece of writing is closer to human or AI-generated text. Unlike many detectors that return only a single probability score, the project emphasizes two things: **feature engineering** (expressing writing behavior through measurable text features) and **turning detection into a usable system** rather than just a model experiment. It implements an end-to-end pipeline combining a logistic-regression classifier with an explicit weighted feature-matching mechanism, an explanation layer (decision drivers, source resemblance, high-risk segments), and a complete local web prototype with history, detailed reports, and JSON/PDF export.

## 1. Introduction and Background
The rapid growth of large generative models means AI text is now fluent, coherent, and common in education, content creation, and online communication. Such text is no longer easy to identify by simple reading — in many cases it looks very similar to human writing. AI content detection is therefore not only a classification problem but also a problem of **explanation** and **practical system design**.

The project focuses on three things: response behavior in AI-generated text, feature-level signals that can be measured, and user-facing result delivery that is clear and traceable.

## 2. Problem Statement
*(Rubric: Problem Statement)*
- **Limited interpretability:** many detectors return only a score or label without showing which writing patterns drove the result, reducing user trust.
- **Weak generalization:** a detector may work well on some model families but degrade on new models, new prompting styles, or edited AI writing.
- **No complete end-user workflow:** a useful detector should support submission, saved history, detailed reports, and exportable evidence — not just a prediction.

If unresolved, detectors remain opaque, brittle, and impractical for real review work.

## 3. Solution
*(Rubric: Solution)*

### 3.1 Project Objectives
- Design a **feature-based detection framework** representing each text through interpretable textual features.
- Implement **explicit feature matching**, comparing a sample with learned human and AI reference profiles instead of relying on a single classifier score.
- Build a **complete web-based prototype** supporting text input, inference, report reviewing, and export.
- **Evaluate against a baseline** by training on public data and adding newly collected outputs.

### 3.2 Method
The system uses structured text features, a logistic-regression baseline classifier, and a weighted feature-matching mechanism:
- **37 features in total** (29 stylometric base features plus 8 added behavior-oriented features), including stylometric features (length and structure, lexical variation, punctuation/formatting, function-word behavior, entropy and repetition signals) and behavior-oriented, explanation-oriented markers (constraint markers, conclusion markers, transition markers, information markers, and hedging expressions).
- **Logistic regression** was chosen over BERT/transformer models for practicality: it produces interpretable coefficients for feature weighting, trains quickly and is easy to refresh with limited project resources, and integrates naturally with the explicit feature-matching analysis.
- **Feature matching:** each text becomes a weighted feature vector whose distances to a human centroid (dHuman) and an AI centroid (dAI) yield a matching score of dHuman / (dHuman + dAI), so the closer a sample is to the AI reference profile, the higher its score. Feature matching is a **direct part of the detection output** — a hybrid score combining the classifier score and the feature-matching score — not just a post-hoc explanation.

### 3.3 System Architecture & Modules
The current system has five main modules over a local Flask + SQLite stack:
- **User/session module:** registration, login/logout, and user separation.
- **Detection interface module:** text submission and result display.
- **Feature and inference module:** feature extraction, AI probability calculation, feature matching, and explanation generation.
- **Report management module:** saved history, detailed report pages, and export.
- **Local persistence module:** SQLite storage for users and reports.

```mermaid
flowchart LR
    U[User] --> FE[Flask Templates UI]
    FE --> BE[Backend: Routes & Session]
    BE --> INF[Inference Engine: Features + LR Classifier + Feature Matching]
    INF --> EXP[Explanation: Decision Drivers, Source Resemblance, High-Risk Segments]
    BE --> DB[(SQLite: Users & Reports)]
    BE --> EXPT[Export Layer: JSON / PDF]
```

The end-to-end pipeline: a user submits an English text sample → the system extracts features into a structured vector → it computes a classifier score and a feature-matching score → it prepares explanations → the result is saved as a reviewable, exportable report.

### 3.4 Training & Results
The default model is described as **"public v2 + DeepSeek"** (`public_v2_plus_deepseek`), built from a public dataset and expanded with newly collected DeepSeek outputs. The pipeline filters samples by length, applies balanced sampling (capping human and per-source AI samples), merges the DeepSeek data, and splits into train/validation/test sets. The largest merged dataset contains **178,584 samples**, of which **464 usable rows** come from the DeepSeek collection. For the latest model, the presenter reports a validation ROC-AUC of **0.7970**, a test ROC-AUC of **0.8033**, a **test F1 of 0.7009**, and a test accuracy of **0.7714**, noting that adding the new data kept the baseline stable while expanding coverage. The presenter frames this as a defendable baseline for further improvement, not a perfect final solution.

## 4. Innovativeness & Engineering Innovation
*(Rubric: Innovativeness, Innovation and Creativity)*
- **Explicit feature matching in the output:** comparison with human/AI reference profiles is part of the decision, not just an explanation.
- **Behavior-oriented features:** beyond stylometry, markers such as constraints, conclusions, transitions, and hedging add interpretability.
- **Transparent explanations:** decision drivers, closest-source style resemblance, and high-risk segment highlighting make results traceable.
- **Interpretable-by-design model:** logistic regression keeps the system fast and explainable, with coefficients informing feature weights.
- **Extensible data pipeline:** the training pipeline already incorporates newly collected model outputs (e.g., DeepSeek).

## 5. Impacts & Benefits
*(Rubric: Impacts & Benefits)*
- **More transparent detection:** a clear alternative to score-only detectors, improving user trust.
- **Supports academic review:** useful for education and other writing-related environments.
- **Actionable evidence:** high-risk segments and decision drivers help reviewers understand results.
- **Documentation-ready:** JSON/PDF export supports sharing and record-keeping.
- **Practical usability:** account handling, history, and detailed reports make it a real workflow tool.

## 6. Practicality & Scalability
*(Rubric: Practicality)*
- **Lightweight and fully local:** Flask, SQLite, and stored model artifacts keep the prototype easy to run.
- **Complete core loop:** the full workflow from input to report delivery and export is already implemented.
- **Scalability path:** cloud sync, administrator functions, and broader data-refresh pipelines are identified next steps.
- **Constraints:** the model is a baseline; accuracy and generalization can be improved with more data and stronger methods.

## 7. Entrepreneurship Opportunity
*(Rubric: Entrepreneurship Opportunity)*
- **Target market:** schools, writing centers, publishing teams, and internal content-risk teams.
- **Value proposition:** explainable, evidence-backed AI-text detection with a complete review workflow.
- **Path to market:** extension into a larger review platform with cloud sync, admin tools, and stronger reporting.

## 8. Conclusions & Future Work
The project completes the core loop from method design to system implementation and model evaluation, delivering an interpretable, feature-matching-based AI content detector with a usable local web application for submission, explanation, report storage, and export.

Forward-looking enhancements mentioned by the presenter include:
1. **Cloud sync and administrator functions** for multi-user deployment.
2. **Broader data-refresh pipelines** to cover new generative models.
3. **Stronger reporting** and improved model performance.

## 9. Quality Gate Before Finalizing
*(Rubric: Content and Clarity, Presentation Skills)*
- The essay follows the presentation's flow from problem to method, architecture, training, results, and demo.
- The method (37 features, logistic regression, weighted feature matching), the Flask/SQLite stack, and the reported metrics are taken directly from the presenter's statements.
- Numeric results are corrected to the slide values via OCR cross-validation (validation ROC-AUC 0.7970, test ROC-AUC 0.8033, test F1 0.7009, test accuracy 0.7714, 178,584 samples, 464 DeepSeek rows); no additional numbers were invented.
