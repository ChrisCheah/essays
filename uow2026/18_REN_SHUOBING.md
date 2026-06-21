# Sensory: Advanced Facial Computer Vision Emotion Recognition for Clinical Support

**Presenter:** REN, SHUOBING  
**Specialization:** Intelligent Computing (IC)  
**Project Title/Focus:** Advanced Facial Computer Vision Emotion Recognition for Clinical Support  

---

## Abstract

To address the limitations of simple, single-frame facial classifications and provide stable temporal evidence for psychiatric and behavioral research, this project presents "Sensory"—an Advanced Facial Computer Vision Emotion Recognition Platform for Clinical Support. Engineered with a React and Tailwind CSS frontend, a background REST API (Node.js/Spring Boot), a MySQL/MongoDB relational engine, and high-performance Redis caching, the platform serves as a non-diagnostic research instrument that aggregates live webcam frames into reviewable timeline evidence. The core temporal analysis stack implements entropy-weighted fusion to reduce noise in detector outputs and Exponential Moving Average (EMA) smoothing to mitigate frame-to-frame flicker, generating consensus indications for event logging. Complete with a secure patient-consent module and deepface-powered report layouts, the platform organizes complex facial telemetry into structured clinical insights.

---

## 1. Introduction and Background

In modern technological environments, the demand for efficient, secure, and user-centric software solutions continues to expand rapidly. For this final-year design project, **REN, SHUOBING** presents a comprehensive, production-grade application engineered to address key administrative and operational challenges. 

Hello everyone, my name is Shining Today I will be presiding my CT4 file year project My sensory which stands for sgestic computer vision emotion recognition Traditional emotion recognition often stops at simple image classification labeling your face as happy outside. This project bridges the gap between theoretical software designs and real-world system implementations, contributing valuable solutions to contemporary system engineering.

---

## 2. Problem Statement

Modern operational ecosystems suffer from several fundamental bottlenecks:
- **Inefficient Processing:** Manual logging pathways, siloed spreadsheet records, and paper-based tracking methods lead to errors and significant delays.
- **Data Integrity and Traceability Gaps:** Multi-stakeholder pipelines often lack central auditing, resulting in untrackable modifications, system errors, or loss of historical transparency.
- **Choice Overload and Personalization Issues:** Standard general portals fail to deliver context-specific, intelligent recommendations or visualizations, shifting administrative burdens to end-users.

However, this provides limited volume in real world clinical research The core problem will arise temporal evidence quality Therefore, SMC is explicitly not a diagnostic system It is rigorous research instrument prototype designed to turn real webcam frames into verifiable reviewable session evidence To solve this, we don't just use a blackbox model The co- intelligent computing contribution is our temporal analysis stack built around the sew classifier. To eliminate these limitations, this project designs and delivers a centralized platform unifying diverse user requirements in a highly scalable, web-based ecosystem.

---

## 3. Project Objectives

The project focuses on achieving several key technical and design objectives:
- **Centralized Platform Engineering:** Integrate core services, dynamic trackers, and database catalogs in a clean, unified portal.
- **Robust Multi-Role Governance:** Incorporate tailored dashboards and custom privileges mapping system access ranges accurately.
- **Smart Decision and Analytics Support:** Deliver interactive visual trends, analytics boards, and automated alert flags.
- **High-Performance and Scalable Design:** Ensure zero scheduling conflicts, low-latency database queries, and secure session management.

By targeting these points, the project successfully implements:
> *Specifically, first we implemented entropy weighted fusion to reduce the influence of flight on certain detector outputs Second to eliminate semantic frametoframe flaker will plate EMA smooing with an AR of 0 2 too Third, over this small stream, we utilize a consensus of Zore Cosum and PL for event detection*

---

## 4. System Architecture & Technical Stack

To isolate computational workloads from standard web transactions while ensuring top-tier reliability under load, the platform employs a decoupled, multi-tier system layout:

```mermaid
graph TD
    Client[React/Tailwind Presentation Layer] --> |Asynchronous API REST Calls| Server[Core Web Services Controller]
    Server --> |Structured Schemas / Cache| DB[(Database / Caching Layer)]
```

- **Presentation Layer (Frontend):** Configured with modern frontend technologies including **React**, styled with **Tailwind CSS**. State handlers execute dynamic UI transitions and coordinate visual reporting charts.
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
> *This model design combined with a sync job polling ensures that hybrid tasks like PDF reports generation network blocks the new video acquisition interface Notice the dashboard on the below pared by deep face generate high information section reports and visual dashboards based on the data including road charts, events, timeline charts and sentiment distribution pie charts*

---

## 6. Engineering Innovations

The system moves beyond classical templates by incorporating several innovative features:
1. **Explainable Diagnostic/Matching Pipelines:** Users are not just presented with isolated percentages or classifications; instead, they receive detailed comparative indicators, charts, or parameter variables explaining why a prediction was made.
2. **Dynamic Transaction/Scheduling Locks:** By enforcing synchronous database operations, the platform prevents concurrent scheduling issues or double-booking conflicts during peak operational hours.
3. **Automated Warning / Safety baselines:** The platform monitors metrics dynamically, alerting users or supervisors when safety parameters drop below predetermined limits.

These innovations deliver considerable benefits:
> *This is an informed consent screen that informs users prior to beginning that the system will capture data via the camera to perform realistic emotion tracking and uh it's basically starts that the results cannot replace a professional clinical diagnosis*

---

## 7. Conclusions & Future Work

We also explicitly acknowledge our lipications, facial expression and latex probability and cannot replace psychiatric is however this is exactly the volume of SNV It doesn't diagnose It organize massive visual data into highly structured evidence Empowering human experts to make better decisions That concludes my presentation Thank you. By combining modern responsive layouts with robust database auditing, secure authentication, and smart recommendation pipelines, the system delivers an active, highly usable software product suitable for real-world deployment.

### Future Enhancements:
- **Mobile Handheld Integrations:** Launch specialized React Native applications to enable field scanning and direct notifications on mobile devices.
- **Adaptive Machine Learning retrainings:** Train advanced neural sequence models to continuously refine recommendation metrics based on historical usage waves.
- **SMTP Communication Channels:** Automate email notifications to alert regional managers or customers of high-priority system actions.
