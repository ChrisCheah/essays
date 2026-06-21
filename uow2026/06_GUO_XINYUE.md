# Carbon Footprint Tracker: A Green Software Engineering Approach

**Presenter:** GUO, XINYUE  
**Specialization:** Software Engineering (SE)  
**Project Title/Focus:** A Green Software Engineering Approach  

---

## Abstract

This project introduces a comprehensive, web-based Carbon Footprint Tracker designed to promote sustainable commuting in Penang, aligning with Sustainable Development Goals 11 (Sustainable Cities and Communities), 12 (Responsible Consumption and Production), and 13 (Climate Action). Built using a decoupled three-tier architecture with a React-based Tailwind CSS frontend, Node.js/Express web services, and relational MySQL database storage with Redis caching, the application enables commuters to track daily trips via preset and custom routes. Key features include instantaneous calculations of carbon dioxide emissions and calorie expenditures, progress statistics, and peer gamification elements such as customizable goals, progress badges, and level metrics. This platform bridges green software engineering principles with low-cost computing analytics to deliver an interactive, behavioral-change environment ready for real-world deployment.

---

## 1. Introduction and Background

In modern technological environments, the demand for efficient, secure, and user-centric software solutions continues to expand rapidly. For this final-year design project, **GUO, XINYUE** presents a comprehensive, production-grade application engineered to address key administrative and operational challenges. 

Good day everyone My project is carbon footprint track a green software world engineering approach It's a mobile for survive application designed for sustainable commuting in Pinang The system helps users record daily commuting activities calculate the carbon emissions and calorie expenditure meetings statistic and maintain low carbon habits through gamification. This project bridges the gap between theoretical software designs and real-world system implementations, contributing valuable solutions to contemporary system engineering.

---

## 2. Problem Statement

Modern operational ecosystems suffer from several fundamental bottlenecks:
- **Inefficient Processing:** Manual logging pathways, siloed spreadsheet records, and paper-based tracking methods lead to errors and significant delays.
- **Data Integrity and Traceability Gaps:** Multi-stakeholder pipelines often lack central auditing, resulting in untrackable modifications, system errors, or loss of historical transparency.
- **Choice Overload and Personalization Issues:** Standard general portals fail to deliver context-specific, intelligent recommendations or visualizations, shifting administrative burdens to end-users.

Find the campus weekly reports and notifications Daily committee is part of everyday urban life Every trip by car, motorcycle, bus or cycling create a different environmental impact However, this impact is usually invisible to ordinary commuters People may know that low carbon travel is important but they often do not know how much carbon they are daily transport to generate This creates a practical problem commuting happen every day but carbon awareness does not happen automatically. To eliminate these limitations, this project designs and delivers a centralized platform unifying diverse user requirements in a highly scalable, web-based ecosystem.

---

## 3. Project Objectives

The project focuses on achieving several key technical and design objectives:
- **Centralized Platform Engineering:** Integrate core services, dynamic trackers, and database catalogs in a clean, unified portal.
- **Robust Multi-Role Governance:** Incorporate tailored dashboards and custom privileges mapping system access ranges accurately.
- **Smart Decision and Analytics Support:** Deliver interactive visual trends, analytics boards, and automated alert flags.
- **High-Performance and Scalable Design:** Ensure zero scheduling conflicts, low-latency database queries, and secure session management.

By targeting these points, the project successfully implements:
> *The project has four main objectives The first objective is to track a daily committing emissions The second objective is to provide carbon capacity and calorie feedback bikes The target users opinion commuters, university students, university staff and off work who want to pract for understanding and improve their community impact The system also allows user to set goals*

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
> *It includes the main page such as home record friends and profile Next I will demonstrate the record page This page provide two recording mode preset roots and custom roots This page convert commute records into video insights The set the statistics page also including transport distribution and commut time map Finally, the profer page summarizes the user's personal information, label, experience, and progress*

---

## 6. Engineering Innovations

The system moves beyond classical templates by incorporating several innovative features:
1. **Explainable Diagnostic/Matching Pipelines:** Users are not just presented with isolated percentages or classifications; instead, they receive detailed comparative indicators, charts, or parameter variables explaining why a prediction was made.
2. **Dynamic Transaction/Scheduling Locks:** By enforcing synchronous database operations, the platform prevents concurrent scheduling issues or double-booking conflicts during peak operational hours.
3. **Automated Warning / Safety baselines:** The platform monitors metrics dynamically, alerting users or supervisors when safety parameters drop below predetermined limits.

These innovations deliver considerable benefits:
> *Every trip by car, motorcycle, bus or cycling create a different environmental impact Without a simple trick in true user may continue their usual travel habits without understanding the environmental difference between different transport modes It should help user record routine trips quickly, understand the result immediately and return to the set more regularly So users can understand both environmental impact and health related benefits It calculates carbon emissions, carbon safety, college feedback and display the results draw to support long-term motivation*

---

## 7. Conclusions & Future Work

The primary SDG alignment of this project is SDG30 climate action because the system will help users understand track and reduce community related carbon emissions It's also rel to 11 certain commits and commutes by supporting more certain sustainable computing behavior and SDJ 12 responsible comperson and production by encouraging more responsible transport choice In conclusion, Curric software engineer practice is created a practical working and system for certain committee in Vina The system combine computer recording carbon and color recognition deskification friendly weekly reports and notification into one integrated mobile web system Overall this project demonstrate how low cost computing analytics and the sustainable software design and be combined into a practical carbon tracking platform Thank you for watching my presentation. By combining modern responsive layouts with robust database auditing, secure authentication, and smart recommendation pipelines, the system delivers an active, highly usable software product suitable for real-world deployment.

### Future Enhancements:
- **Mobile Handheld Integrations:** Launch specialized React Native applications to enable field scanning and direct notifications on mobile devices.
- **Adaptive Machine Learning retrainings:** Train advanced neural sequence models to continuously refine recommendation metrics based on historical usage waves.
- **SMTP Communication Channels:** Automate email notifications to alert regional managers or customers of high-priority system actions.
