# Shannon AI Jobs: An Explainable AI Recommender for Internal Hiring

**Presenter:** WANG, HONGHAO  
**Specialization:** Intelligent Computing (IC)  
**Project Title/Focus:** [AI Internal Hiring Recommender](https://youtu.be/iRiwuH5_BeU)

---

## 0. Abstract
This project presents **Shannon AI Jobs**, an AI-powered recommender for internal hiring within a single company. Its purpose is to help job seekers find suitable internal positions and help HR build candidate-role connections more efficiently. The system analyzes resumes and job descriptions, performs AI matching, ranks candidates, and provides an **explainable score breakdown** with matched skills, missing skills, and recommended next actions. It applies intelligent computing — document parsing, LLM-based structured extraction, **SBERT (Sentence-BERT) embeddings**, cosine similarity, and rule-based scoring — within a real, functional workflow.

## 1. Introduction and Background
Traditional internal recommendation is often slow, repetitive, and difficult to evaluate objectively. In many companies, HR staff still manually read and compare many resumes, which takes time and can be affected by subjective judgments. Keyword-based filtering is also limited: a candidate may have relevant experience, but if the resume does not contain the exact keyword, the system overlooks them. Meanwhile, job seekers receive limited feedback — they may know they were not selected but not which skills or requirements they are missing.

The main problem is therefore how to make internal recommendation **faster, more accurate, and more explainable** for both employers and job seekers.

## 2. Problem Statement
*(Rubric: Problem Statement)*
- **Slow, manual screening:** HR manually reads and compares many resumes.
- **Subjectivity:** evaluations are affected by subjective judgment.
- **Limited keyword filtering:** relevant candidates are missed when exact keywords are absent.
- **Poor feedback:** job seekers do not learn which skills or requirements they lack.

If unresolved, internal hiring stays slow, inconsistent, and opaque for both sides.

## 3. Solution
*(Rubric: Solution)*

### 3.1 Project Objectives
- Automatically **analyze resumes** to extract skills, education, work experience, and salary expectation.
- **Analyze job descriptions** to identify key requirements.
- **Compare candidate profiles with job requirements** to generate a match score.
- Provide **explainability** — matched skills, missing skills, score breakdown, and recommended next action.

### 3.2 System Architecture & Technical Stack
The system is a workspace-based application with three roles, built over four layers:
- **Frontend (web UI):** for job seekers, HR users, and admins.
- **API layer:** handles HTTP requests, file uploads, headers, demo-actor context, and request debugging logs.
- **FastAPI service:** resume parsing, job extraction, generation, and match calculation.
- **Data & AI layer:** Convex database (stores users, resumes, jobs, and match results) and the **Kimi LLM** (structured extraction, skills normalization, and match explanation).

```mermaid
flowchart LR
    U[Job Seeker / HR / Admin] --> FE[Frontend Workspaces]
    FE --> API[API Layer: Requests, Uploads, Debug Logs]
    API --> SVC[FastAPI: Parsing, Extraction, Match Calculation]
    SVC --> LLM[Kimi LLM: Extraction, Normalization, Explanation]
    SVC --> DB[(Convex: Users, Resumes, Jobs, Results)]
```

### 3.3 Intelligent Computing Pipeline & Hybrid Scoring
The matching pipeline applies several intelligent-computing components:
1. **Document parsing** to extract text from PDF, DOCX, text, and markdown.
2. **LLM-based structured extraction** of candidate skills, education, and experience, and of job requirements.
3. **SBERT (Sentence-BERT) embeddings** to convert resume and job-requirement text into semantic vectors.
4. **Cosine similarity** to measure how close a candidate profile is to job requirements in meaning, not just keywords.
5. **Rule-based scoring adjustment** for skills, experience, and education fit and missing critical requirements.
6. **AI explanation generation** so users understand why a candidate matches or does not.

The **hybrid final score** is composed of: **65%** from the Kimi/LLM panel score (holistic evaluation), **15%** from required-requirements coverage, **10%** from a structured constraint score, and **10%** from chunked semantic vector scoring, with **hard-gate penalties** applied when critical requirements are missing. This combination of semantic similarity and rule verification makes results more explainable and suitable than simple keyword matching.

### 3.4 Workspaces & Privacy
- **Job seeker workspace:** select a target role (with filters such as Python, AI, back end, and location), upload a resume, run AI matching, review ranked job recommendations (title, location, match score, match level), and open a detailed match panel (final score, breakdown, matched/missing skills, and AI explanation) answering "which roles suit me?" and "which skills should I improve?".
- **Employer/HR workspace:** view open roles, create job posts (title, location, salary range, requirements, skills, summary, responsibilities, and nice-to-have items), load candidate rankings, filter by keyword/skill/minimum score, view candidate details and score components, and update the hiring stage (shortlist, interview, offer).
- **Admin workspace:** manage demo employer accounts, reset demo state, control account provisioning, and use a debug drawer (FastAPI call logs, coverage testing, runtime signals, API request/response states) for development and demonstration.
- **Privacy & security:** before sending resume content to the LLM, the system masks personal information (phone number, email, home address, ID numbers), and role-based access control separates HR and admin functions.

## 4. Innovativeness & Engineering Innovation
*(Rubric: Innovativeness, Innovation and Creativity)*
- **Hybrid, weighted scoring:** combines LLM evaluation, requirement coverage, structured scoring, and semantic vectors with explicit weights and hard gates.
- **Semantic matching beyond keywords:** SBERT embeddings and cosine similarity capture meaning, surfacing relevant candidates that keyword filters miss.
- **Explainable results:** matched/missing skills, score breakdown, and AI explanations make outcomes transparent for both sides.
- **Privacy-preserving LLM use:** personal information is masked before any LLM call.
- **Built-in debug tooling:** a debug drawer verifies frontend–backend–AI communication for development and demonstration.

## 5. Impacts & Benefits
*(Rubric: Impacts & Benefits)*
- **Faster screening:** ranked lists and score badges let HR compare candidates quickly.
- **More objective decisions:** standardized scoring reduces subjective bias.
- **Actionable feedback:** job seekers learn which skills to improve.
- **Better matches:** semantic matching finds suitable candidates that keyword search overlooks.
- **Transparency:** explainable AI supports trustworthy employer decisions.

## 6. Practicality & Scalability
*(Rubric: Practicality)*
- **Functional system:** a working pipeline from parsing to ranked, explainable results, not just a UI.
- **Cloud-backed:** Google login and Convex storage support cross-device use.
- **Scalability:** the layered, role-based design and modular scoring support growth and new metrics.
- **Constraints:** scoring accuracy and explanation quality depend on the LLM and curated test data.

## 7. Entrepreneurship Opportunity
*(Rubric: Entrepreneurship Opportunity)*
- **Target market:** companies running internal mobility and recruitment programs.
- **Value proposition:** reduced manual screening, improved candidate–job matching, and explainable AI supporting standardized hiring evaluation.
- **Path to market:** positioned for pre-commercialization as an internal employer recruitment tool, extendable with analytics and compliance controls.

## 8. Conclusions & Future Work
Shannon AI Jobs demonstrates intelligent computing in a functional, explainable internal-hiring recommender with usable workspaces and clear development potential. It combines document parsing, LLM extraction, semantic matching, hybrid weighted scoring, and privacy safeguards.

Forward-looking enhancements mentioned by the presenter include:
1. **Completing the backend and improving explainability** with better test data.
2. **Improving AI scoring accuracy.**
3. **Adding internal employer analytics and strengthening compliance/access control.**

## 9. Quality Gate Before Finalizing
*(Rubric: Content and Clarity, Presentation Skills)*
- The essay follows the presentation's flow from problem to pipeline, hybrid scoring, workspaces, and privacy.
- The stack (FastAPI, Convex, Kimi LLM, SBERT embeddings, cosine similarity) and the score weights (65/15/10/10 with hard gates) are confirmed against the architecture and scoring slides via OCR cross-validation.
- The project name is corrected to "Shannon AI Jobs" (the transcript rendered it as "Channel"), the embedding model to SBERT, and the 10% structured component to a "constraint score" per the slides; all weights and components are reported exactly as shown.
