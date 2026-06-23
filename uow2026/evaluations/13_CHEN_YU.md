# Deep Evaluation — CHEN, YU (Face Recognition Attendance System)

## 1. Problem Evaluation
The problem is simple, practical, and easy to justify: attendance takes time, manual methods cause friction, and proxy attendance is a real concern.

**Strengths**
- Straightforward classroom relevance.
- Good focus on fraud prevention and teacher convenience.
- Easy for evaluators to understand the value immediately.

**Weaknesses**
- Face recognition attendance is a known, mature idea.
- The problem statement does not address privacy or consent concerns as part of the initial problem framing.

**Verdict**: Strong practical problem, but not a novel one.

## 2. Solution Evaluation
The system design is appropriate for a classroom prototype.

**What fits well**
- Student registration + image collection + teacher-controlled attendance flow is coherent.
- SQLite is acceptable for prototype-scale class management.
- CSV export supports practical reporting.

**What is weaker**
- LBPH is lightweight but weak compared with modern face-recognition pipelines.
- Real deployment would need better robustness, liveness checks, and privacy controls.
- Lighting, camera angle, and spoofing remain meaningful risks.

**Verdict**: Good prototype fit, but technically limited for real-world robustness.

## 3. Innovation Evaluation
Innovation is limited.

**Positive points**
- Multi-face recognition in one frame is useful.
- Self-service face capture reduces teacher overhead.

**Limits**
- LBPH-based face attendance is standard coursework territory.
- The anti-proxy claim is incomplete without anti-spoofing/liveness.

**Verdict**: Functional and practical, but low novelty.

## 4. Entrepreneurship Opportunity
There is real market familiarity here, but not strong differentiation.

**Why someone might pay**
- Schools and training centers often want faster attendance.
- Camera-based deployment is relatively inexpensive.

**Risks**
- Privacy/legal barriers.
- Mature competition and many institutions already have options in this category.

**Would I pay for it?**
- **Maybe, but only with stronger liveness, privacy, and robustness.**

## Final Verdict
A practical attendance automation project with clear utility, but low novelty and significant robustness/privacy issues before serious deployment.
