# Shan AI Jobs: Explainable AI-Powered Internal Talent Matching and Recommendation Platform

**Presenter:** WANG, HONGHAO  
**Specialization:** Intelligent Computing (IC)  
**Project Title/Focus:** Explainable AI-Powered Internal Talent Matching and Recommendation Platform  

---

## Abstract

Addressing the slow and highly subjective nature of traditional manual processes in corporate HR departments, this design project presents "Shan AI Jobs," an Explainable AI-Powered Internal Talent Matching and Recommendation Platform. Developed with a decoupled client-server architecture consisting of a React.js and Tailwind CSS frontend, a robust API gateway backend, MySQL/MongoDB catalogs, and Redis session memory, the platform establishes tailored environments for employees, HR specialists, and system administrators. The system automatically parses user resumes and internal job descriptions to extract crucial parameters (including skills, education levels, historical work experience, and salary expectations). Key innovations feature an explainable scoring engine that visually details matching criteria, a lightweight developer testing workspace, and API execution debug logs, significantly accelerating recruitment cycles with absolute transparency.

---

## 1. Introduction and Background

In modern technological environments, the demand for efficient, secure, and user-centric software solutions continues to expand rapidly. For this final-year design project, **WANG, HONGHAO** presents a comprehensive, production-grade application engineered to address key administrative and operational challenges. 

Good morning everyone My name is Wuha Today I will present my project Shan AI jobs an AI powered internal recommended for internal hering with a single company It main purpose is to help job seekers find a suitable internal position and help HR and defense strong connection more efficiently. This project bridges the gap between theoretical software designs and real-world system implementations, contributing valuable solutions to contemporary system engineering.

---

## 2. Problem Statement

Modern operational ecosystems suffer from several fundamental bottlenecks:
- **Inefficient Processing:** Manual logging pathways, siloed spreadsheet records, and paper-based tracking methods lead to errors and significant delays.
- **Data Integrity and Traceability Gaps:** Multi-stakeholder pipelines often lack central auditing, resulting in untrackable modifications, system errors, or loss of historical transparency.
- **Choice Overload and Personalization Issues:** Standard general portals fail to deliver context-specific, intelligent recommendations or visualizations, shifting administrative burdens to end-users.

The system supports resing, job description, analyzing, AIB machine and uh collecting ranking, explainable score breakdown and debugging tools for development and demonstration The key focus of this project is to show how international compute can be applied to a realant workflow It's not only a user interface but also a fun functional systems with an explanable machine algorithms and fixure internal development potential Traditional internal recommended is often slow repetited and difficult to evolute objectively In many companies employer staff still need to manually read and compare many results This process takes times and can be affected by subjectives John mentions. To eliminate these limitations, this project designs and delivers a centralized platform unifying diverse user requirements in a highly scalable, web-based ecosystem.

---

## 3. Project Objectives

The project focuses on achieving several key technical and design objectives:
- **Centralized Platform Engineering:** Integrate core services, dynamic trackers, and database catalogs in a clean, unified portal.
- **Robust Multi-Role Governance:** Incorporate tailored dashboards and custom privileges mapping system access ranges accurately.
- **Smart Decision and Analytics Support:** Deliver interactive visual trends, analytics boards, and automated alert flags.
- **High-Performance and Scalable Design:** Ensure zero scheduling conflicts, low-latency database queries, and secure session management.

By targeting these points, the project successfully implements:
> *The system supports resing, job description, analyzing, AIB machine and uh collecting ranking, explainable score breakdown and debugging tools for development and demonstration It's not only a user interface but also a fun functional systems with an explanable machine algorithms and fixure internal development potential Traditional internal recommended is often slow repetited and difficult to evolute objectively Therefore the main problems we want to slow this how to make internal recommended faster more accurately and more explanable for both employer and the jobseker to solve this problem channel AI jobs provides an AIdriven internal recommended machine systems the systems automatically analyzing results contents and extract key information such as skills educations work exper experiments and salary inspection In this workspace, users can select a target row, upload their results, run AI machine, will rank jobs recommendations and check detailed machine experiments*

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
> *It's not only a user interface but also a fun functional systems with an explanable machine algorithms and fixure internal development potential This role visit design makes the systems easier to use and easier to demonstrate The first lawyer is the wheel front is pro user interface for jobseker hi users and anime users After that the systems applies role bid on cron The systems helps us understand their suitable for internal roles The systems also use role visit assist control to spears HR and Adams channel AI jobs has the potential for precomunizations as an internal employer recruitment tools for a single company*

---

## 6. Engineering Innovations

The system moves beyond classical templates by incorporating several innovative features:
1. **Explainable Diagnostic/Matching Pipelines:** Users are not just presented with isolated percentages or classifications; instead, they receive detailed comparative indicators, charts, or parameter variables explaining why a prediction was made.
2. **Dynamic Transaction/Scheduling Locks:** By enforcing synchronous database operations, the platform prevents concurrent scheduling issues or double-booking conflicts during peak operational hours.
3. **Automated Warning / Safety baselines:** The platform monitors metrics dynamically, alerting users or supervisors when safety parameters drop below predetermined limits.

These innovations deliver considerable benefits:
> *It's not only a user interface but also a fun functional systems with an explanable machine algorithms and fixure internal development potential In many companies employer staff still need to manually read and compare many results Therefore the main problems we want to slow this how to make internal recommended faster more accurately and more explanable for both employer and the jobseker to solve this problem channel AI jobs provides an AIdriven internal recommended machine systems the systems automatically analyzing results contents and extract key information such as skills educations work exper experiments and salary inspection As a result, the systems can reduce manual scoring efforts and improve the transportction of internal recommended discret In this workspace, users can select a target row, upload their results, run AI machine, will rank jobs recommendations and check detailed machine experiments*

---

## 7. Conclusions & Future Work

The systems also include a lightwe its workspace The Adam workspace is mainly used for systems demonstration and testing Thems can create demo employer cos deleter processing The systems also includes a debug drawing The debug drawings can display the pen line processing past the API call logs and more Right now I will create a new employer account. By combining modern responsive layouts with robust database auditing, secure authentication, and smart recommendation pipelines, the system delivers an active, highly usable software product suitable for real-world deployment.

### Future Enhancements:
- **Mobile Handheld Integrations:** Launch specialized React Native applications to enable field scanning and direct notifications on mobile devices.
- **Adaptive Machine Learning retrainings:** Train advanced neural sequence models to continuously refine recommendation metrics based on historical usage waves.
- **SMTP Communication Channels:** Automate email notifications to alert regional managers or customers of high-priority system actions.
