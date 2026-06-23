# OCR Cross-Validation Pilot (2 Projects)

**Date:** 2026-06-23
**Goal:** Use the extracted slide OCR (`tmp/<id>_<NAME>/ocr_*.txt`) to cross-check the transcript-derived essays, correct/enrich technical facts, and re-score more accurately.
**Pilot scope:** 2 of 20 projects, chosen to represent the two specializations and a mid-tier band (most room to move): **01_CHANG_HONGQIAN (SE)** and **13_CHEN_YU (IC)**.

---

## 1. Method
1. Read `ocr_<name>.txt` (deduplicated slide text) for each pilot.
2. Diff slide evidence against the essay's stated stack, metrics, and module/architecture claims.
3. Apply only slide-verified corrections/additions to the essay (no invented facts).
4. Re-apply the rubric in `uow2026/SCORING_INSTRUCTIONS.md` and update `uow2026/CopilotScore.MD`.

---

## 2. Findings & Edits

### 2.1 Project 01 — CHANG, HONGQIAN (MRP Inventory, SE)
Slides exposed concrete security/stack facts the transcript essay had **omitted**:

| Item | Essay before | Slide (OCR) evidence | Action |
| --- | --- | --- | --- |
| Authentication | "secure login" (generic) | "Apply **JWT** login, **CAPTCHA**, **Malaysia phone validation**" (Objectives slide); "**JWT authentication \| requireRole middleware \| page/button permissions**" (Architecture slide) | Added JWT, CAPTCHA, phone validation, `requireRole` middleware |
| Frontend libs | "React" | "React + **Axios**", "**Recharts** dashboard", "**XLSX** export/import" | Named Axios/Recharts/XLSX |
| Categories | "six material categories" (unnamed) | Dashboard lists Raw Materials, Mechanical Parts, Electrical Components, Tools & Equipment, Consumables, Safety Materials | Named all six |
| API surface | not stated | `/auth`, `/materials`, `/restock-requests` REST routes | Added REST API detail |

**Impact on score:** The verified auth/RBAC depth (JWT + `requireRole` middleware + CAPTCHA + input validation) directly satisfies the **Solution (35%)** rubric criteria for "technical soundness / implementation details," which the vague essay under-credited.
**Solution: 7 → 8. Total: 70.5 → 74.0 (+3.5).**

### 2.2 Project 13 — CHEN, YU (Face Attendance, IC)
Slides **corrected** several inaccuracies and added precision:

| Item | Essay before | Slide (OCR) evidence | Action |
| --- | --- | --- | --- |
| Model | "LBP" | "Train **LBPH** Face Model" (module diagram) | Corrected to LBPH |
| Database | "SQL database" (generic) | "**SQLite** Database — Users, Students, Courses, Enrollments, Attendance" | Corrected to SQLite + named tables |
| Model artifacts | not stated | "Trained Model Files: **trainer.yml & labels.json**" | Added |
| Sample count | "around 15 face photos" | "**Sample Count: 50**" (Student Information page) | Corrected to 50 |
| Threshold | not stated | "**Recognition Threshold: 70** — lower confidence is better" | Added |

**Impact on score:** Corrections improved **factual accuracy** but the project remains a conventional LBPH approach; the rubric level is unchanged.
**No score change (69.5).** This is itself a useful result: OCR confirmed the technical tier rather than inflating it.

---

## 3. Outcome Summary

| Project | Spec | Before | After | Δ | Nature of change |
| --- | --- | --- | --- | --- | --- |
| 01 CHANG_HONGQIAN | SE | 70.5 | 74.0 | +3.5 | Recovered omitted security/stack depth |
| 13 CHEN_YU | IC | 69.5 | 69.5 | 0.0 | Accuracy corrections (LBPH, SQLite, counts) |

**Both essays are now slide-faithful.** One score moved (under-credited solution recovered); one stayed (genuinely conventional). Neither required invented facts — every change traces to a frame in the OCR file.

---

## 4. Recommendation: Proceed with the remaining 18 — **Yes (selectively).**

**Why proceed:**
- Even in a mid-tier sample, OCR surfaced material that ASR transcripts miss: dense architecture slides, exact library/model names, thresholds, and DB engines. Slides are the highest-signal source for the **Solution (35%)** category.
- The cost is low: OCR is already extracted for all 20; this is a read-and-diff pass, no re-recording.
- It hardens defensibility — every technical claim becomes traceable to an on-screen frame.

**How to prioritize (don't treat all 18 equally):**
1. **High priority — SE/full-stack and security-heavy projects** (e.g., 09, 11, 12, 19) where transcripts tend to blur auth/DB/middleware specifics that slides spell out. Best score-accuracy upside.
2. **Medium — IC/algorithmic projects** (e.g., 05, 14, 16, 18) to confirm exact model names, hyperparameters, and metrics.
3. **Low/skip-able — already slide-validated** (03, 15, 20 are confirmed in repo memory and read tightly to their slides).

**Caveats observed:**
- OCR is noisy (rotated/garbled tokens, background-template text). Treat only clearly-repeated, legible slide text as evidence; ignore decorative/template strings (see the IoT false-positive note for project 03 in repo memory).
- Expect most changes to be **accuracy** fixes; only a minority will move a score. That is the correct, honest outcome.

**Suggested next step:** Run the same diff pass over the 4 high-priority SE projects first, then reassess whether the remaining IC set warrants the full sweep.

---

## 5. Batch 2 — High + Medium Priority (8 Projects)

**Date:** 2026-06-24
**Scope:** HIGH (SE/security: 09, 11, 12, 19) and MEDIUM (IC/algorithmic: 05, 14, 16, 18), same read-and-diff method as the pilot.

### 5.1 Key slide-verified findings

| Project | Spec | Most material OCR findings | Nature |
| --- | --- | --- | --- |
| 09 LI_WENWEI | SE | AI Campus Assistant is **implemented** (essay had it in future work); real-time **WebSocket** push; 70% attendance red-highlight; 15-min QR expiry; billing payment methods (Alipay/WeChat/Bank/Campus Card); role-namespaced emails; complaint workflow states | Recovered under-credited depth |
| 11 LIU_YE | SE | **Corrected** language overclaim (6 → English/Chinese-Simplified/French only); named **Youdao** API (not only LibreTranslate); code playground (Python 3.14, JDK22, GCC13.2, Node20); 6 quiz types; 3-way comparison | Correction + enrichment |
| 12 ZHANG_MENGLEI | SE | **Recovered** backend = **FastAPI** + SQLAlchemy + Controller-Service-DAO (was "unspecified"); Vue.js 2; 8 order categories; 4 urgency levels; 10 test cases pass; 23 tables | Recovered key omission |
| 19 WANG_HONGHAO | IC | **Corrected** name Channel → **Shannon AI Jobs**; BERT → **SBERT** (Sentence-BERT); "candidate score" → "constraint score"; coverage testing | Accuracy refinement |
| 05 FENG_ZIYAO | SE | **Corrected** name NewFlex → **NeuFlix**; 19-endpoint Flask API + JWT; SQLite WAL; Docker/Gunicorn/Nginx; 64-dim/MSE; per-model metrics (MF/GMF/NeuMF) | Correction + enrichment |
| 14 CHEN_ZE | IC | Algorithm labeled **"Pure KNN"** on slides (essay said "weighted KNN"); all weight rules / Euclidean / hybrid CB confirmed | Terminology alignment |
| 16 HAN_YUXUAN | IC | **Corrected** test F1 0.633 → **0.7009** (+ ROC-AUC 0.8033, accuracy 0.7714); model `public_v2_plus_deepseek`; 37 features = 29 stylometric + 8 behavior | Metric correction |
| 18 REN_SHUOBING | IC | Emotion detector is an **ensemble**: **DeepFace + Gemini** (+ RetinaFace/MTCNN face detection), not DeepFace alone; sliding Z-score; PELT optional | Recovered method detail |

### 5.2 Score outcomes

| Project | Spec | Before | After | Δ | Reason |
| --- | --- | --- | --- | --- | --- |
| 09 LI_WENWEI | SE | 69.5 | 74.0 | +4.5 | Solution 7→8, Innovativeness 6→7 (AI assistant/WebSocket/QR-expiry recovered) |
| 12 ZHANG_MENGLEI | SE | 75.5 | 76.0 | +0.5 | Presentation 7→8 ("backend unspecified" penalty resolved by FastAPI recovery) |
| 11 LIU_YE | SE | 71.0 | 71.0 | 0.0 | Additions offset the corrected language overclaim |
| 19 WANG_HONGHAO | IC | 78.0 | 78.0 | 0.0 | Name/model accuracy refinements only |
| 05 FENG_ZIYAO | SE | 82.0 | 82.0 | 0.0 | Name fix + metric enrichment, tier unchanged |
| 14 CHEN_ZE | IC | 79.0 | 79.0 | 0.0 | Terminology alignment ("Pure KNN") |
| 16 HAN_YUXUAN | IC | 78.0 | 78.0 | 0.0 | Metric correction (F1 up), tier unchanged |
| 18 REN_SHUOBING | IC | 85.0 | 85.0 | 0.0 | Ensemble detail strengthens but stays at 9/Solution |

**Net:** only 2 of 8 scores moved (09 +4.5, 12 +0.5). The other 6 were accuracy/defensibility improvements with no tier change — the same honest pattern as the pilot. As predicted, the **SE/security projects carried the score-moving upside**; IC edits mostly confirmed the existing tier.

### 5.3 Combined recommendation (10 projects processed)

Across pilot + batch (01, 13, 05, 09, 11, 12, 14, 16, 18, 19), **3 scores moved (01 +3.5, 09 +4.5, 12 +0.5)**, all SE projects where slides recovered auth/backend depth the transcript blurred. The remaining edits hardened factual accuracy without inflating scores. The pass is low-cost (OCR already extracted) and worthwhile primarily for **SE/full-stack** essays; for already-tight IC essays it mainly buys defensibility. Remaining unprocessed projects: 02, 04, 06, 07, 08, 10, 17 (plus already-validated 03, 15, 20).

---

## 6. Batch 3 — Remaining Projects (7) — Full Sweep Complete

**Date:** 2026-06-23
**Scope:** 02, 04, 06, 07, 08, 10 (SE) and 17 (IC). With this batch all 20 projects have been OCR-cross-validated.

### 6.1 Key slide-verified findings

| Project | Spec | Most material OCR findings | Nature |
| --- | --- | --- | --- |
| 02 DENG_QINWEN | SE | Added **JWT + Bcrypt** security, **Sequelize** ORM, **Axios**, **Chart.js** (12 analytics sub-tabs + CSV), reverse-logistics damage tracking with image links; roles Administrator/Cashier | Recovered stack/security detail |
| 04 DONG_ZHEKUN | SE | **No change** — slides fully confirm the essay (four-tier arch, Prisma/SQLite, Gemini AI Chat Service, modules, alerts) | Confirmed as-is |
| 06 GUO_XINYUE | SE | **React 19**; full transport modes (petrol/EV/carpool/motorcycle/bus/train-LRT/walk/cycle, eco-labels); **node-cron**; **SQL.js** offline; **HTTPS+JWT**; levels/XP + streaks; collections (friendships, weeklyReports) | Enrichment |
| 07 HE_RUIJIE | SE | **No change** — arch confirmed; own stack not shown on slides (the Java/Tomcat/MySQL tokens are from a résumé displayed in the demo UI, a deliberate red herring — NOT added) | Confirmed; avoided false add |
| 08 LI_JIACHENG | SE | Added **TypeScript/Expo Router**, **Firebase Auth REST**, **Expo Notifications**; 7-state lifecycle (Submitted→…→Verified); 5-item risk checklist; request categories; dashboard KPIs; clarified payment is a **mock flow** | Enrichment + honesty fix |
| 10 LI_ZHE | SE | Recovered **Supabase** backend + **Google OAuth 2.0**; three roles (Learner/Student/Admin); content counts (11 units/330 words, 11 grammar, 30 listening) | Recovered backend/auth |
| 17 LUO_LIUJIA | IC | **Corrected** misassigned metrics (247 tool-caller cases / 198 local tests / 6 booking paths / 3 skill checks / 5 live-provider — essay had invented "9/9"); tool "rules"→**search_route**; removed unsupported "browser automation" overclaim | Correction + honesty fix |

### 6.2 Score outcomes — no moves

All 7 totals unchanged (02 78.5, 04 73, 06 81, 07 76.5, 08 78.5, 10 73, 17 86). Reasons: the SE Solutions here were already credited at 8 (02, 06, 08) so the recovered detail confirmed rather than lifted the tier; 10 stays at Solution 7 (objectives genuinely thin despite the recovered Supabase/OAuth stack); 04/07 needed no edits; 17's changes were honesty corrections (it was already at 86). Notably the score-moving upside seen in 01/09/12 came from genuinely *under-credited* gaps — absent here.

### 6.3 Final summary — all 20 projects validated

- **Scores moved (3, all SE, under-credited gaps recovered):** 01 70.5→74.0, 09 69.5→74.0, 12 75.5→76.0.
- **Corrections worth noting (honesty):** 13 (LBP→LBPH), 11 (language overclaim), 19 (BERT→SBERT, name), 16 (F1 0.633→0.7009), 17 (misassigned metrics + dropped "browser automation"), 05 (NewFlex→NeuFlix), 14 (Pure KNN), 18 (DeepFace+Gemini ensemble).
- **Confirmed as-is:** 03, 04, 07, 15, 20.
- **Red-herring avoided:** 07 (résumé stack on a demo screen), 03 (IoT template graphic) — neither added.

**Bottom line:** OCR cross-validation made every technical claim traceable to a slide and moved only 3 scores (the honestly under-credited SE projects). Its primary value is **defensibility and accuracy**, not score inflation.
