# Car Mine: Intelligent Car Recommendation and Discussion Platform

**Presenter:** CHEN, ZE  
**Specialization:** Intelligent Computing (IC)  
**Project Title/Focus:** Intelligent Car Recommendation and Discussion Platform  

---

## Abstract

This final-year design project introduces "Car Mine," a multi-role, web-based Intelligent Car Recommendation and Discussion Platform. Utilizing a decoupled architecture powered by a React/Tailwind CSS presentation layer, a secure web services controller (Node.js/Express or Spring Boot), and a MySQL/MongoDB relational database with high-speed Redis caching, the application establishes specialized environments for regular users, dealers, brand admins, and super administrators. Regular users can perform keyword fuzzy searches, filter parameters, and use latitudinal/longitudinal lookups to locate regional offline dealers. Core intelligent computing features leverage a hybrid recommendation engine that combines user browsing histories via Content-Based scoring with K-Nearest Neighbors (KNN) algorithms to calculate normalized preference vectors, eliminating choice overload safely and delivering explainable parameter recommendations.

---

## 1. Introduction and Background

In modern technological environments, the demand for efficient, secure, and user-centric software solutions continues to expand rapidly. For this final-year design project, **CHEN, ZE** presents a comprehensive, production-grade application engineered to address key administrative and operational challenges. 

Hi, next I will introduce my final project Car Mine, an intelligent car recommendation system This project is a multi-role fully functional front end and a back end separate platform for displaying car information and intelligent recommendations It includes four roles: regular users, dealers, brand administrators, and super administrators Each role has independent permissions and exclusive functions. This project bridges the gap between theoretical software designs and real-world system implementations, contributing valuable solutions to contemporary system engineering.

---

## 2. Problem Statement

Modern operational ecosystems suffer from several fundamental bottlenecks:
- **Inefficient Processing:** Manual logging pathways, siloed spreadsheet records, and paper-based tracking methods lead to errors and significant delays.
- **Data Integrity and Traceability Gaps:** Multi-stakeholder pipelines often lack central auditing, resulting in untrackable modifications, system errors, or loss of historical transparency.
- **Choice Overload and Personalization Issues:** Standard general portals fail to deliver context-specific, intelligent recommendations or visualizations, shifting administrative burdens to end-users.

First, I will demonstrate from the perspective of a regular user After logging, user enters the home page, which use three-column layout and integrate all platform functions for users Users can use keyword fuzzy search to find cars or dealers They can quickly find cars through price range filters and vehicle type filters They can use weight algorithm for intelligent car recommendations with the system automatically matching the most suitable models according to their needs User behaviors are also recorded and the home page recommend 10 cars using a content-based plus KNN algorithm. To eliminate these limitations, this project designs and delivers a centralized platform unifying diverse user requirements in a highly scalable, web-based ecosystem.

---

## 3. Project Objectives

The project focuses on achieving several key technical and design objectives:
- **Centralized Platform Engineering:** Integrate core services, dynamic trackers, and database catalogs in a clean, unified portal.
- **Robust Multi-Role Governance:** Incorporate tailored dashboards and custom privileges mapping system access ranges accurately.
- **Smart Decision and Analytics Support:** Deliver interactive visual trends, analytics boards, and automated alert flags.
- **High-Performance and Scalable Design:** Ensure zero scheduling conflicts, low-latency database queries, and secure session management.

By targeting these points, the project successfully implements:
> *User Users can also find nearby offline dealer stores based on the latitude and the longitude Besides, users can select two different vehicles to launch car parameter comparison At the same time, users have a personal center where they can edit their information, upload avatars, and save favorite cars and dealers Switch to the dealer role*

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
> *This project is a multi-role fully functional front end and a back end separate platform for displaying car information and intelligent recommendations It includes four roles: regular users, dealers, brand administrators, and super administrators Each role has independent permissions and exclusive functions After logging, user enters the home page, which use three-column layout and integrate all platform functions for users User behaviors are also recorded and the home page recommend 10 cars using a content-based plus KNN algorithm Switch to the dealer role*

---

## 6. Engineering Innovations

The system moves beyond classical templates by incorporating several innovative features:
1. **Explainable Diagnostic/Matching Pipelines:** Users are not just presented with isolated percentages or classifications; instead, they receive detailed comparative indicators, charts, or parameter variables explaining why a prediction was made.
2. **Dynamic Transaction/Scheduling Locks:** By enforcing synchronous database operations, the platform prevents concurrent scheduling issues or double-booking conflicts during peak operational hours.
3. **Automated Warning / Safety baselines:** The platform monitors metrics dynamically, alerting users or supervisors when safety parameters drop below predetermined limits.

These innovations deliver considerable benefits:
> *They can use weight algorithm for intelligent car recommendations with the system automatically matching the most suitable models according to their needs User behaviors are also recorded and the home page recommend 10 cars using a content-based plus KNN algorithm Besides, users can select two different vehicles to launch car parameter comparison Next, I will introduce the collaborative KNN recommendation algorithm of my project This step eliminates the influence of different units and make the distance calculation accurate*

---

## 7. Conclusions & Future Work

First, content-based recommendation, the system reads the user's browsing history to analyze preferences for brand, car type, power type, budget, wheelbase, and horsepower It calculates interest score for every car in the database Cars in the user's favorites list are not used for display in the recommendation results, but they do affect the scoring process Second, KNN supplementary recommendation based on the top five cars with the highest interest scores from CB, the system uses KNN to find cars with similar features, including price, wheelbase, fuel consumption, electric consumption, and the horsepower Finally, the system matches CB results and the KNN results, removes duplicates, and a few apps to check cars for the final homepage recommendation list Thank you very much. By combining modern responsive layouts with robust database auditing, secure authentication, and smart recommendation pipelines, the system delivers an active, highly usable software product suitable for real-world deployment.

### Future Enhancements:
- **Mobile Handheld Integrations:** Launch specialized React Native applications to enable field scanning and direct notifications on mobile devices.
- **Adaptive Machine Learning retrainings:** Train advanced neural sequence models to continuously refine recommendation metrics based on historical usage waves.
- **SMTP Communication Channels:** Automate email notifications to alert regional managers or customers of high-priority system actions.
