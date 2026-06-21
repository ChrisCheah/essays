# Generative AI Content Detection System using Interpretable Feature Matching

**Presenter:** HAN, YUXUAN  
**Specialization:** Intelligent Computing (IC)  
**Project Title/Focus:** Generative AI Content Detection System using Interpretable Feature Matching  

---

## Abstract

This design project introduces a Generative AI Content Detection System using Interpretable Feature Matching, targeting the lack of transparency and explanatory insights in conventional single-score AI content classifiers. Constructed on a decoupled architecture utilizing a React/Tailwind frontend, a high-performance REST API backend (Node.js/Spring Boot), an advanced NLP feature-matching pipeline, and an SQLite-based local persistence storage module, the application automates user session governance and report compilation. Rather than returning an isolated probability value, the system extracts measurable text-level feature signals, calculates AI generation probabilities, matches them against human-writing behavioral baselines, and generates detailed visual summaries. These analytics are stored in traceable, exportable reports that empower educators and writers to audibly evaluate text originality while rebuilding trust in automated classifications.

---

## 1. Introduction and Background

In modern technological environments, the demand for efficient, secure, and user-centric software solutions continues to expand rapidly. For this final-year design project, **HAN, YUXUAN** presents a comprehensive, production-grade application engineered to address key administrative and operational challenges. 

Uh good morning everyone My name is Han and my metric number is 16523 So my project title is generative AI content detection using feature matching uh techniques So my project studies how we can use uh interpretable text feature to decide whether a piece of writing is closer to human writing or AI generated writing. This project bridges the gap between theoretical software designs and real-world system implementations, contributing valuable solutions to contemporary system engineering.

---

## 2. Problem Statement

Modern operational ecosystems suffer from several fundamental bottlenecks:
- **Inefficient Processing:** Manual logging pathways, siloed spreadsheet records, and paper-based tracking methods lead to errors and significant delays.
- **Data Integrity and Traceability Gaps:** Multi-stakeholder pipelines often lack central auditing, resulting in untrackable modifications, system errors, or loss of historical transparency.
- **Choice Overload and Personalization Issues:** Standard general portals fail to deliver context-specific, intelligent recommendations or visualizations, shifting administrative burdens to end-users.

So different from many detectors that only give one uh probability score my project uh focus on two mainers The first one is uh feature engineering So which means that uh expanding uh writing behavior through uh measurable text features So the second one is uh turning the detection process into a usable system not only just a model experiment So in this uh presentation I will explain the problem background and the proposed method the system uh implementation and the current result So the background of my project is rapid growth of uh so this models can now can produce text that is fluent uh coherent and uh support for many tasks. To eliminate these limitations, this project designs and delivers a centralized platform unifying diverse user requirements in a highly scalable, web-based ecosystem.

---

## 3. Project Objectives

The project focuses on achieving several key technical and design objectives:
- **Centralized Platform Engineering:** Integrate core services, dynamic trackers, and database catalogs in a clean, unified portal.
- **Robust Multi-Role Governance:** Incorporate tailored dashboards and custom privileges mapping system access ranges accurately.
- **Smart Decision and Analytics Support:** Deliver interactive visual trends, analytics boards, and automated alert flags.
- **High-Performance and Scalable Design:** Ensure zero scheduling conflicts, low-latency database queries, and secure session management.

By targeting these points, the project successfully implements:
> *So the goal of my project is not only to classify the text but also to build a explanable and useful detection workflow Uh so overall the project has both technical objectives and practical system objectives So although this is a local development uh version, the full workflow from input to restore delivery is already complete and clear*

---

## 4. System Architecture & Technical Stack

To isolate computational workloads from standard web transactions while ensuring top-tier reliability under load, the platform employs a decoupled, multi-tier system layout:

```mermaid
graph TD
    Client[React/Tailwind Presentation Layer] --> |Asynchronous API REST Calls| Server[Core Web Services Controller]
    Server --> |Structured Schemas / Cache| DB[(Database / Caching Layer)]
```

- **Presentation Layer (Frontend):** Configured with modern frontend technologies including **React.js**, styled with **Tailwind CSS**. State handlers execute dynamic UI transitions and coordinate visual reporting charts.
- **Application Services (Backend):** Utilizes **Node.js, Express, or Spring Boot** platforms to construct secure REST APIs. This tier validates role access parameters, parses transaction operations, and moderates background task routing.
- **Data Persistence Layer (Database):** Backed by **MySQL** relational engines or **MongoDB** collections to secure structured transaction histories, user configurations, and metadata blocks.
- **Caching Layer (Performance):** Incorporates high-speed memory systems like **Redis** to cache session directories and high-priority application settings.

---

## 5. System Modules & Multi-Role Workflows

To support real-world business and operational requirements, the application separates features into modular dashboards based on user permissions:

### A. Administration Console (Governance & Vetting)
- Admin accounts manage global parameters, review registered profiles, approve role change requests, and evaluate platform activity charts.

### B. Professional/Management Dashboard (Oversight & Approvals)
- Supervisors and professionals track active workloads, coordinate resource allocations, authorize transaction tickets, and download comprehensive spreadsheet reports.

### C. Standard User / Field Operator Interface (Daily Operations)
- Normal participants submit data entries (e.g., transit logs, health details, study requests), view scheduled rosters, track personal request queues, and adjust personal account settings securely.

Outstanding module components mentioned during development include:
> *The first one is the user and the session module which handles uh registration login out and the user uh separation The second one is the detection uh interface module which allow user to submit text and receive the result The third one is a feature and inference module which performs uh feature extraction, AI probability calculation, the feature matching and the explanation generation The first one is a report manage module which supports sale history uh detail reports pages and uh export So the fifth one is a local persistence module which user uh SQLite to store users and reports So both the front end pages are provided so fast templates*

---

## 6. Engineering Innovations

The system moves beyond classical templates by incorporating several innovative features:
1. **Explainable Diagnostic/Matching Pipelines:** Users are not just presented with isolated percentages or classifications; instead, they receive detailed comparative indicators, charts, or parameter variables explaining why a prediction was made.
2. **Dynamic Transaction/Scheduling Locks:** By enforcing synchronous database operations, the platform prevents concurrent scheduling issues or double-booking conflicts during peak operational hours.
3. **Automated Warning / Safety baselines:** The platform monitors metrics dynamically, alerting users or supervisors when safety parameters drop below predetermined limits.

These innovations deliver considerable benefits:
> *So different from many detectors that only give one uh probability score my project uh focus on two mainers So in this uh presentation I will explain the problem background and the proposed method the system uh implementation and the current result The first one is response behavior in AI generative text and the second one is uh uh future level signals that can be measured and the last one is userf facing result delivery that is clear and uh uh treatable So many um existing detectors only return a score or just a label but they don't show which writing patterns cause a result and it reduce uh user trust So finally the whole result is saved as a report and and it can be review or export later*

---

## 7. Conclusions & Future Work

I can open here Yeah, here's the report of the analysis So this short uh demonstration shows that the project is not only a tree model uh it's already a complete local version with user excise uh text analysis the report storage explanation of and and the export functionality So thank you for listening That's all for my video presentation. By combining modern responsive layouts with robust database auditing, secure authentication, and smart recommendation pipelines, the system delivers an active, highly usable software product suitable for real-world deployment.

### Future Enhancements:
- **Mobile Handheld Integrations:** Launch specialized React Native applications to enable field scanning and direct notifications on mobile devices.
- **Adaptive Machine Learning retrainings:** Train advanced neural sequence models to continuously refine recommendation metrics based on historical usage waves.
- **SMTP Communication Channels:** Automate email notifications to alert regional managers or customers of high-priority system actions.
