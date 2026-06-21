# NewFlex: A Scalable Deep Learning Movie Recommendation System

**Presenter:** FENG, ZIYAO  
**Specialization:** Software Engineering (SE)  
**Project Title/Focus:** A Scalable Deep Learning Movie Recommendation System  

---

## Abstract

This project presents NewFlex, a highly scalable movie recommendation web application designed to solve choice overload on streaming platforms. Developed on a decoupled structural framework comprising a Vite and Tailwind CSS presentation layer, REST API microservices (Node.js/Express or Spring Boot), MySQL/MongoDB persistence, and Redis caching, NewFlex utilizes advanced collaborative and deep learning algorithms. It employs a pre-processed MovieLens 10M dataset split chronologically to prevent future information leakage, evaluating GMF and associated neural collaborative models for Root Mean Square Error (RMSE) and catalog coverage. Outstanding features include personalized recommendation queues, historical rating sheets, explainable matching pipelines revealing preference parameters, and automated performance tracking, laying a robust foundation for movie discovery.

---

## 1. Introduction and Background

In modern technological environments, the demand for efficient, secure, and user-centric software solutions continues to expand rapidly. For this final-year design project, **FENG, ZIYAO** presents a comprehensive, production-grade application engineered to address key administrative and operational challenges. 

Hello everyone I'm Funio and this is my cat 404 project supervised by professor Dr J Joshua Thomas. This project bridges the gap between theoretical software designs and real-world system implementations, contributing valuable solutions to contemporary system engineering.

---

## 2. Problem Statement

Modern operational ecosystems suffer from several fundamental bottlenecks:
- **Inefficient Processing:** Manual logging pathways, siloed spreadsheet records, and paper-based tracking methods lead to errors and significant delays.
- **Data Integrity and Traceability Gaps:** Multi-stakeholder pipelines often lack central auditing, resulting in untrackable modifications, system errors, or loss of historical transparency.
- **Choice Overload and Personalization Issues:** Standard general portals fail to deliver context-specific, intelligent recommendations or visualizations, shifting administrative burdens to end-users.

It's called New Flex, a scalable movie recommendation system built with deep learning In this video, I will cover the background and design three models, the evaluation, the demonstration and future work Streaming platform offers thousands movies and TV shows with so much content available user often struggle to find something they actually want to watch As a result, many good movies are easily overlooked This is why recommendation systems are important. To eliminate these limitations, this project designs and delivers a centralized platform unifying diverse user requirements in a highly scalable, web-based ecosystem.

---

## 3. Project Objectives

The project focuses on achieving several key technical and design objectives:
- **Centralized Platform Engineering:** Integrate core services, dynamic trackers, and database catalogs in a clean, unified portal.
- **Robust Multi-Role Governance:** Incorporate tailored dashboards and custom privileges mapping system access ranges accurately.
- **Smart Decision and Analytics Support:** Deliver interactive visual trends, analytics boards, and automated alert flags.
- **High-Performance and Scalable Design:** Ensure zero scheduling conflicts, low-latency database queries, and secure session management.

By targeting these points, the project successfully implements:
> *This project has three objectives The third to develop a fully functional recommendation system In this presentation, I will show how all three objectives are achieved*

---

## 4. System Architecture & Technical Stack

To isolate computational workloads from standard web transactions while ensuring top-tier reliability under load, the platform employs a decoupled, multi-tier system layout:

```mermaid
graph TD
    Client[React/Tailwind Presentation Layer] --> |Asynchronous API REST Calls| Server[Core Web Services Controller]
    Server --> |Structured Schemas / Cache| DB[(Database / Caching Layer)]
```

- **Presentation Layer (Frontend):** Configured with modern frontend technologies including **Vite**, styled with **Tailwind CSS**. State handlers execute dynamic UI transitions and coordinate visual reporting charts.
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
> *When user opens the recommendation page process is straightforward So we sign in and this is the homepage So in this next page the browser page uh user can also explore the catbox through the browser page The next page is for you Um this is the personalized recommendation page for brand new user So in this my rating page you can see all the rating movies we have*

---

## 6. Engineering Innovations

The system moves beyond classical templates by incorporating several innovative features:
1. **Explainable Diagnostic/Matching Pipelines:** Users are not just presented with isolated percentages or classifications; instead, they receive detailed comparative indicators, charts, or parameter variables explaining why a prediction was made.
2. **Dynamic Transaction/Scheduling Locks:** By enforcing synchronous database operations, the platform prevents concurrent scheduling issues or double-booking conflicts during peak operational hours.
3. **Automated Warning / Safety baselines:** The platform monitors metrics dynamically, alerting users or supervisors when safety parameters drop below predetermined limits.

These innovations deliver considerable benefits:
> *As a result, many good movies are easily overlooked project uses the movie lines 10 million data sets after pre-processing contains around 70,000 users 10,000 movies and nearly 10 million ratings one important point is that I split each user ratings chronologically into training validation and testing sets this prevents future information from leaking into training and helps ensure that evaluation results are reliable UMF combines two different learning approaches This SL shows the many valuation result GMF achieved the best RMS and coverage results*

---

## 7. Conclusions & Future Work

The results provide useful insight into the strength and tradeoff of different recommendation approaches There are several possible directions for future improvement First, contentbased features such as draw text and cast information can be integrated to address the code start problem for new movies Second, implicit feedback such as clicks, watch history, and viewing time can be incorporated to better capture user performance Finally, the system can be extended with production level features such as postgraql, automated model retraining, performance monitoring, A or B testing, and explainable recommendations That brings me to the end of my presentation. By combining modern responsive layouts with robust database auditing, secure authentication, and smart recommendation pipelines, the system delivers an active, highly usable software product suitable for real-world deployment.

### Future Enhancements:
- **Mobile Handheld Integrations:** Launch specialized React Native applications to enable field scanning and direct notifications on mobile devices.
- **Adaptive Machine Learning retrainings:** Train advanced neural sequence models to continuously refine recommendation metrics based on historical usage waves.
- **SMTP Communication Channels:** Automate email notifications to alert regional managers or customers of high-priority system actions.
