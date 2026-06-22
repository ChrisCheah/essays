# Video-to-Essay Conversion Protocol & Instructions

This document provides a reusable, step-by-step instruction protocol for automating or manually executing the conversion of student/project showcase videos into comprehensive academic or professional essays.

---
## Rules
- Do not invent technologies, metrics, architecture, or deployment details.
- If evidence is incomplete, say so.
- Treat auto transcripts as noisy evidence; verify critical terms (tools, metrics, module names) before using them.
- Do not update critical facts (especially tech stack, metrics, architecture, roles) unless they are validated against transcript or on-screen visual evidence.
- If any correction is requested, re-check the source evidence first, then update the essay; never apply critical detail changes blindly.

## 📋 System Setup & Dependencies

To execute the automated transcript retrieval step, ensure the following Python setup is available in your workspace:

1. **Python Environment**: Python 3.10+ is recommended.
2. **Library Requirements**:
   - `youtube-transcript-api` (For retrieving YouTube video captions/subtitles)
   - `openpyxl` (Optional, if parsing details from Excel registers)

Install dependencies directly in your workspace terminal:
```powershell
py -m pip install youtube-transcript-api openpyxl
```

---

## ⚙️ The Conversion Workflow

For each video link, execute the following standardized steps:

### Step 1: Extract Video Identifier
***List of videos:*** uow2026\project_list.MD
Extract the persistent 11-character video ID from the YouTube link.
* For `https://youtu.be/dsK3lI_tTZw` -> ID: `dsK3lI_tTZw`
* For `https://www.youtube.com/watch?v=yFhmjVGHAHE` -> ID: `yFhmjVGHAHE`

### Step 2: Fetch the Transcript
Execute a Python script or module to pull down the transcript. Fall back on localized or auto-generated subtitles if manually uploaded captions are unavailable:

```python
from youtube_transcript_api import YouTubeTranscriptApi

video_id = "dsK3lI_tTZw"
try:
    api = YouTubeTranscriptApi()
    # Try fetching manual english, or fallback to auto-generated or translation
    transcript_data = api.fetch(video_id, languages=['en', 'zh', 'zh-CN'])
    full_text = " ".join([item.text for item in transcript_data])
    print(f"Success! Fetched {len(full_text)} characters.")
except Exception as e:
    print(f"Could not fetch transcript: {e}")
```

### Step 2.1: Mitigate Accent-Driven Transcript Errors
Use this verification pass before writing the essay when speakers have strong accents or fast delivery:

1. **Prioritize domain anchors first**
   - Verify product name, framework/library names, database names, deployment platform, and numeric claims.
   - If a claim cannot be verified from transcript + video visuals, label it as "not clearly stated in the video".

2. **Cross-check with visual evidence**
   - Use on-screen slides, architecture diagrams, IDE screenshots, GitHub pages, and UI labels as higher-confidence evidence.
   - Prefer visible text over uncertain spoken words.

3. **Apply a two-pass rewrite**
   - Pass A: Draft from transcript.
   - Pass B: Correct nouns, technical terms, and numbers using visual/contextual evidence.

4. **Use conservative wording for low-confidence segments**
   - Write: "the presenter appears to indicate...", "the demo suggests...", or "exact metric not clearly audible".
   - Do not output exact numbers, model names, or architecture details unless verified.

5. **Build a small project glossary per student**
   - Keep a list of confirmed terms and reuse them consistently throughout the essay.
   - This reduces repeated ASR mistakes (for example, tool names misheard in multiple timestamps).

#### ⚠️ Handling "Disabled Subtitles":
If subtitles are completely disabled on YouTube, extract metadata (video descriptions, titles, or presentation slides) and construct progress-oriented paragraphs about the specified software domain.

---

## ✍️ Structure & Rubrics of the Generated Essay

Every generated essay must be formatted using Markdown (MD) syntax and structured using the following Academic Pitch Rubrics:

```
# [Detailed Project Title]

**Presenter:** [Full Name]  
**Specialization:** [Software Engineering (SE) / Intelligent Computing (IC)]  
**Project Title/Focus:** [Brief Title Keyword](https://youtu.be/VIDEO_ID)  

---

## 0. Abstract
A brief overview of the research topic, methodology, findings, and significance.

## 1. Introduction and Background
- Detail the real-world domain (SME Retail, University Booking, Precise Agriculture, Clinical Research, etc.).
- Elaborate on context metrics. Keep the vocabulary aligned to professional industry papers.

## 2. Problem Statement
*(Rubric: Problem Statement)*
- Format 3-4 bullet points detailing structural and technical bottlenecks (e.g. manual entry speed lags, choice overload, no real-time locks, lack of audit registers).
- Describe the immediate operational impact if these problems remain unresolved.
- Demonstrate a thorough understanding of the problem's scope and relevance with supporting evidence.

## 3. Solution
*(Rubric: Solution)*

### 3.1 Project Objectives
- Detail centralized platform goals.
- Group goals into target achievements (centralized database, custom routing workflows, visual reporting charts, and multi-role operations).

### 3.2 System Architecture & Technical Stack
- Draw a clean client-server `mermaid` flowchart diagram visualizing data layers.
- Detail layer responsibilities:
  - **Frontend:** React, Tailwind CSS, Recharts, Vite (State validation and responsive UI elements).
  - **Backend Layer:** Node.js + Express / Spring Boot (Business constraints and transaction handlers).
  - **Data Persistence:** Relational MySQL maps or unstructured MongoDB collections (Relational stability).
  - **Caching Engine:** Redis (Performance optimizations, fast logins, session caches).

### 3.3 System Modules & Multi-Role Workflows
- Detail the features available to each user role:
  - Administrative Console controls.
  - Manager/Supervisor consoles.
  - Operator / Standard User portals.

## 4. Innovativeness & Engineering Innovation
*(Rubric: Innovativeness, Innovation and Creativity)*
- Outline 2-3 specific technical enhancements featured in the prototype:
  - Explainable Matching Algorithms (TF-IDF cosine metrics, KNN breakdowns, transparent score plots).
  - Concurrency Locks preventing double-booking schedules.
  - Proactive Safety baselines (alert alarms, low-stock notifications).
- Highlight unique or novel ideas that distinguish this project from conventional approaches.

## 5. Impacts & Benefits
*(Rubric: Impacts & Benefits)*
- Describe the real-world impact on the target domain (community labs, SMEs, clinics, universities).
- Quantify anticipated improvements where possible (time saved, error reduction, throughput gains).
- Explain the broader societal or industry contribution of the project.

## 6. Practicality & Scalability
*(Rubric: Practicality)*
- Assess feasibility: current constraints, resource requirements, and deployment readiness.
- Describe scalability considerations (horizontal scaling, multi-tenant support, cloud deployment).
- Identify practical challenges and how they are mitigated in the proposed solution.

## 7. Entrepreneurship Opportunity
*(Rubric: Entrepreneurship Opportunity)*
- Evaluate the project's readiness for pre-commercialization or technology transfer.
- Identify potential target markets, customer segments, or licensing models.
- Outline steps needed to move from prototype to market-ready product.

## 8. Conclusions & Future Work
- Summarize operational impact on target user environments.
- Provide 3 concrete forward-looking enhancement ideas (mobile application compilation, automated SMTP notifications, machine learning sequence routing).

## 9. Quality Gate Before Finalizing
*(Rubric: Content and Clarity, Presentation Skills)*
- Ensure the essay is coherent, logically ordered, and free from unsupported claims.
- Keep terminology consistent and explain technical choices clearly for non-specialist evaluators.
- Include concise figure/table captions where diagrams are used and keep formatting presentation-ready.
```

---
## 🔗 Step 3: Save the Essay
1. **Location**
   - Folder: uow2026\essays
2. **Relative Filename Convention**:
   - Format: `[RowNumber]_[FIRSTNAME]_[LASTNAME].md`
   - Example: `04_DONG_ZHEKUN.md`

## 🔗 Step 4: Document Linking Rules
Ensure that the generated markdown files and the directory index files remain perfectly linked with clean relative paths:

1. **Table Integration in Index Files**:
   - Move or replace plain text names in the `Name` column to Markdown relative links.
   - Replace Video Display Name with `Brief Title Keyword`
   - Syntax: `| [No] | [PRESENTER NAME]([FILENAME].md) | [Spec] | [Brief Title Keyword](https://youtu.be/VIDEO_ID) |`
   - Example: `| 04 | [DONG, ZHEKUN](04_DONG_ZHEKUN.md) | SE | [MRP Inventory](https://youtu.be/nPnH64C5yq0) |`
2. **No Redundancy**:
   - Delete obsolete descriptive fields or separate spreadsheet table columns once they are embedded directly inside the linked name layout.
