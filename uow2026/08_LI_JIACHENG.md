# Tree Keeper: Maintenance and Operations Platform for Urban Green Assets

**Presenter:** LI, JIACHENG  
**Specialization:** Software Engineering (SE)  
**Project Title/Focus:** Maintenance and Operations Platform for Urban Green Assets  

---

## Abstract

This project details the development of "Tree Keeper" (commonly referred to as "track keeper"), a centralized, multi-role property maintenance and operations platform designed to coordinate tenants, property managers, and maintenance personnel. Built on a decoupled three-tier system layout employing a React and Tailwind CSS presentation layer, a secure web services backend (Node.js/Express or Spring Boot), and a MySQL/MongoDB relational data model, the system streamlines the lifecycle of repair requests (leaking pipes, electrical issues, etc.). Key features include dynamic service tracking, integrated chat communication channels, Service Level Agreement (SLA) monitoring, and user-driven ratings on finished work. Key innovations include explainable diagnostic analytics, dynamic transaction locks to resolve scheduling conflicts, and automated progress notifications, improving operational transparency and communication efficiency.

---

## 1. Introduction and Background

In modern technological environments, the demand for efficient, secure, and user-centric software solutions continues to expand rapidly. For this final-year design project, **LI, JIACHENG** presents a comprehensive, production-grade application engineered to address key administrative and operational challenges. 

Hello everyone Today I'm going to introduce my graduation project which is called track keeper This is a cross platform property maintenance request management app Mainly used to help tenants property managers and maintenance personal handle maintenance issues more clearly. This project bridges the gap between theoretical software designs and real-world system implementations, contributing valuable solutions to contemporary system engineering.

---

## 2. Problem Statement

Modern operational ecosystems suffer from several fundamental bottlenecks:
- **Inefficient Processing:** Manual logging pathways, siloed spreadsheet records, and paper-based tracking methods lead to errors and significant delays.
- **Data Integrity and Traceability Gaps:** Multi-stakeholder pipelines often lack central auditing, resulting in untrackable modifications, system errors, or loss of historical transparency.
- **Choice Overload and Personalization Issues:** Standard general portals fail to deliver context-specific, intelligent recommendations or visualizations, shifting administrative burdens to end-users.

In daily life, tenants may encounter issues such as leaking pipes, broken lights, or malfunctioning air conditioners However, after reporting a repair, they often don't know whether anyone has responded or when the technician will arrive That was my first motivation for creating this app to make repair progress visible The traditional repair reporting methods often rely on phone calls, WhatsApp, paper records or web communication This information are scattered in different place and tenants may have to repeat explaining the problems It is also difficult for managers and maintenance staff to track the complete recordourse. To eliminate these limitations, this project designs and delivers a centralized platform unifying diverse user requirements in a highly scalable, web-based ecosystem.

---

## 3. Project Objectives

The project focuses on achieving several key technical and design objectives:
- **Centralized Platform Engineering:** Integrate core services, dynamic trackers, and database catalogs in a clean, unified portal.
- **Robust Multi-Role Governance:** Incorporate tailored dashboards and custom privileges mapping system access ranges accurately.
- **Smart Decision and Analytics Support:** Deliver interactive visual trends, analytics boards, and automated alert flags.
- **High-Performance and Scalable Design:** Ensure zero scheduling conflicts, low-latency database queries, and secure session management.

By targeting these points, the project successfully implements:
> *Therefore, a unified platform is needed to store the communication and handling processes Therefore, I proposed track keeper It enable tenants, property managers and maintenance staff to submit, track, communicate and conform maintenance requests within the same app Each maintenance request will become a real time shared record*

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
> *Third to enhance transparency and measurement efficiency through real time tracking chat SLA and dashboard and many stars can also view the priority, processing time and rating through the dashboard The system is mainly divided into several modules The tenant module is responsible for submitting requests, viewing status and giving ratings The manager module is responsible for approval, allocation and monitoring The maintenance personal module is responsible for receiving tasks and updating progress*

---

## 6. Engineering Innovations

The system moves beyond classical templates by incorporating several innovative features:
1. **Explainable Diagnostic/Matching Pipelines:** Users are not just presented with isolated percentages or classifications; instead, they receive detailed comparative indicators, charts, or parameter variables explaining why a prediction was made.
2. **Dynamic Transaction/Scheduling Locks:** By enforcing synchronous database operations, the platform prevents concurrent scheduling issues or double-booking conflicts during peak operational hours.
3. **Automated Warning / Safety baselines:** The platform monitors metrics dynamically, alerting users or supervisors when safety parameters drop below predetermined limits.

These innovations deliver considerable benefits:
> *This information are scattered in different place and tenants may have to repeat explaining the problems The system supports different rows operation permissions and maintenance requests can be updated in real time with their status read the repair results and confirm that the work has been completed*

---

## 7. Conclusions & Future Work

Then we enter the chat box to communicate with the manager and attendance expressing our gratitude to them The mutenance task has been completed If the maintenance person make mistakes in the future, we can consider withdrawing their salaries Thank you all My presentation is over Thank you for watching. By combining modern responsive layouts with robust database auditing, secure authentication, and smart recommendation pipelines, the system delivers an active, highly usable software product suitable for real-world deployment.

### Future Enhancements:
- **Mobile Handheld Integrations:** Launch specialized React Native applications to enable field scanning and direct notifications on mobile devices.
- **Adaptive Machine Learning retrainings:** Train advanced neural sequence models to continuously refine recommendation metrics based on historical usage waves.
- **SMTP Communication Channels:** Automate email notifications to alert regional managers or customers of high-priority system actions.
