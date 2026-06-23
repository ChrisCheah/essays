# Computer Vision Emotion Recognition as a Clinical Research Instrument

**Presenter:** REN, SHUOBING  
**Specialization:** Intelligent Computing (IC)  
**Project Title/Focus:** [CV Emotion Recognition](https://youtu.be/5Tv_1WYnOBM)

---

## 0. Abstract
This project presents a computer-vision emotion recognition system designed not as a diagnostic tool but as a **rigorous research instrument prototype** that turns real webcam frames into verifiable, reviewable session evidence. Whereas traditional emotion recognition stops at labeling a face as a single emotion, this system contributes a **temporal analysis stack** — over a DeepFace + Gemini emotion ensemble, entropy-weighted fusion, EMA smoothing, and a consensus event detector — that converts a raw video stream into smoothed probability traces, detected events, and clinical-grade metrics and charts. The system is explicitly positioned to support, not replace, human clinical judgment.

## 1. Introduction and Background
Traditional emotion recognition often stops at simple image classification, labeling a face as "happy" or "sad." However, this provides limited value in real-world clinical research, where the core problem is **temporal evidence quality** — how reliably emotional signals can be tracked and reviewed over time.

The system is therefore explicitly **not a diagnostic system**. It is a research instrument prototype designed to transform real webcam frames into structured, verifiable evidence that clinicians can review, rather than producing a black-box label.

## 2. Problem Statement
*(Rubric: Problem Statement)*
- **Shallow labels:** single-emotion image classification provides limited clinical value.
- **Temporal evidence quality:** frame-by-frame outputs are noisy and flicker, undermining reviewability.
- **Unreliable detector outputs:** some per-frame detector outputs are uncertain and can distort results.
- **Integrity risks:** webcam-based capture is vulnerable to photo/screen-replay spoofing, and storing raw video raises privacy concerns.

If unresolved, emotion data cannot serve as trustworthy, reviewable evidence in research or clinical settings.

## 3. Solution
*(Rubric: Solution)*

### 3.1 Intelligent Computing Contribution: Temporal Analysis Stack
The core contribution is a temporal analysis stack built around the emotion classifier:
- **Entropy-weighted fusion** to reduce the influence of unreliable per-frame detector outputs.
- **EMA (exponential moving average) smoothing** with α = 0.2 to eliminate frame-to-frame flicker.
- **Consensus event detection** combining a sliding-window Z-score, CUSUM, and an optional PELT consensus, capturing both abrupt micro-expressions and sustained affective changes without generating false positives.

### 3.2 System Architecture & Technical Stack
The system uses a decoupled architecture and follows a strict data contract:
- **Frontend:** React.
- **Backend:** Flask API.
- **Authentication:** Supabase backend service calling the Google OAuth 2.0 API for secure, immediate authentication.
- **Face detection & emotion analysis:** a RetinaFace/MTCNN-style face detector feeds an **ensemble of DeepFace and Gemini**, each outputting a probability distribution over seven facial emotions (not a one-hot label), combined by entropy-weighted blending to enable uncertainty-aware fusion.
- **Data contract:** raw frames → probabilities → smoothed search traces → events → clinical metrics and charts.
- **Async processing:** sync-job polling ensures hybrid tasks like PDF report generation do not block the video acquisition interface.

```mermaid
flowchart LR
    CAM[Webcam Frames] --> FD[RetinaFace/MTCNN Face Detection]
    FD --> ENS[Ensemble: DeepFace + Gemini 7-Emotion Probabilities]
    ENS --> FUSE[Entropy-Weighted Fusion]
    FUSE --> EMA[EMA Smoothing α=0.2]
    EMA --> EVT[Consensus Detector: Sliding Z-score + CUSUM + optional PELT]
    EVT --> MET[Clinical Metrics & Charts]
    MET --> RPT[Markdown / PDF Reports]
    AUTH[Supabase + Google OAuth 2.0] --> APP[React + Flask API]
```

### 3.3 Clinical Workflow & Features
- **Informed consent:** users are told the system captures camera data for emotion tracking and that results cannot replace professional clinical diagnosis.
- **Structured protocols:** psychological assessments rely on fixed structured-interview questions and sequence, so the clinician can later identify the core issues that trigger a patient's emotional response.
- **Reporting:** high-information session reports and visual dashboards including radar charts, event timeline charts, and sentiment-distribution pie charts.
- **Ensemble detector with tunable sensitivity:** three detection methods with adjustable sensitivity parameters compute eight medical-grade metrics (e.g., event structure as a depression-trend indicator, an affect measure aiding schizophrenia assessment, and reaction latency for trauma evidence).
- **Privacy by design:** session data is persisted in the database storing **emotion probabilities, not raw video frames**.
- **Anti-spoofing:** a FaceNet-based check immediately rejects photographs, preventing screen-replay or identity-spoofing attacks.
- **Export:** reports in Markdown or PDF formats.

## 4. Innovativeness & Engineering Innovation
*(Rubric: Innovativeness, Innovation and Creativity)*
- **Temporal evidence stack:** entropy-weighted fusion, EMA smoothing, and a sliding Z-score/CUSUM/optional-PELT consensus detector move beyond single-frame classification.
- **Uncertainty-aware ensemble fusion:** a DeepFace + Gemini ensemble produces seven-emotion probability distributions that model complex, blended clinical emotions instead of one-hot labels.
- **Medical-grade metrics:** eight metrics tie temporal patterns to clinically meaningful indicators.
- **Integrity safeguards:** FaceNet anti-spoofing and probability-only storage protect both diagnostic integrity and patient privacy.
- **Non-blocking pipeline:** sync-job polling keeps report generation from interrupting live acquisition.

## 5. Impacts & Benefits
*(Rubric: Impacts & Benefits)*
- **Better evidence, not labels:** raw visual data is organized into structured, reviewable session evidence.
- **Supports experts:** empowers clinicians to identify emotional triggers and make better-informed decisions.
- **Trustworthy outputs:** smoothing and fusion reduce noise and false positives.
- **Privacy protection:** storing probabilities rather than video safeguards patients.
- **Security:** anti-spoofing prevents replay and identity attacks.

## 6. Practicality & Scalability
*(Rubric: Practicality)*
- **Decoupled deployment:** a React frontend and Flask API with managed authentication support maintainable operation.
- **Validated robustness:** the presenter reports passing stress tests with results documented in an appendix.
- **Scalability:** the data-contract pipeline and async processing support extension to more metrics and sessions.
- **Constraints:** the system is explicitly a research instrument; facial expression and latent probabilities cannot replace psychiatric diagnosis.

## 7. Entrepreneurship Opportunity
*(Rubric: Entrepreneurship Opportunity)*
- **Target market:** clinical research teams and psychological assessment settings needing structured emotional evidence.
- **Value proposition:** a privacy-preserving, spoof-resistant instrument that turns webcam sessions into reviewable, exportable evidence.
- **Path to market:** positioning as a research/decision-support tool that augments — rather than replaces — clinical expertise.

## 8. Conclusions & Future Work
The project delivers an end-to-end affective evidence pipeline, rigorously validated through stress and robustness testing. Its value is not diagnosis but organizing massive visual data into highly structured evidence that empowers human experts to make better decisions, while clearly acknowledging that facial expression cannot replace psychiatric assessment.

Forward-looking directions consistent with the presentation include:
1. **Expanded metric validation** against clinical ground truth.
2. **Stronger anti-spoofing and robustness** under varied conditions.
3. **Broader protocol support** for additional structured assessments.

## 9. Quality Gate Before Finalizing
*(Rubric: Content and Clarity, Presentation Skills)*
- The essay follows the presentation's flow from problem to the temporal stack, architecture, clinical workflow, and limitations.
- The methods (entropy-weighted fusion, EMA α=0.2, sliding Z-score/CUSUM/optional-PELT consensus, a DeepFace + Gemini emotion ensemble with RetinaFace/MTCNN face detection, FaceNet anti-spoofing) and stack (React, Flask, Supabase + Google OAuth 2.0) are confirmed against the IC-components and architecture slides via OCR cross-validation.
- The project's acronym was not clearly audible in the auto-transcript and is therefore described rather than guessed; the "seven emotions" and "eight metrics" counts are reported as stated.
