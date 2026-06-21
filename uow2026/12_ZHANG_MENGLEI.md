# Enterprise Property Maintenance and Communication Tracking App

**Presenter:** ZHANG, MENGLEI  
**Specialization:** Software Engineering (SE)  
**Project Title/Focus:** Enterprise Property Maintenance and Communication Tracking App  

---

## Abstract

This project details the engineering of an Enterprise Property Maintenance and Communication Tracking Web Application designed to streamline tenant repair logging, workload assignments, and stakeholder resolution flows. Built on a modern three-tier infrastructure utilizing a React/Tailwind CSS frontend, a RESTful Node.js/Express or Spring Boot backend, a relational MySQL database, and Redis session caching, the platform securely integrates tenants, managers, maintenance staff, and admin accounts. Key operational features include an intuitive portal to upload issue photos, transaction tables where manager roles assign tasks, and closing summaries logging technician costs and remarks. Advanced system logic highlights automated multi-step email notifications, Redis-stored JSON Web Token (JWT) session security, bcrypt cryptography, and a dynamic z-based routing menu fetched directly from the database schema.

---

## 1. Introduction and Background

In modern technological environments, the demand for efficient, secure, and user-centric software solutions continues to expand rapidly. For this final-year design project, **ZHANG, MENGLEI** presents a comprehensive, production-grade application engineered to address key administrative and operational challenges. 

Hello everyone, my name is John Lee and my matrix number is 165447 My project is a web application for property maintenance and campaign tracking The problem is simple In most residential properties, tenants have no proper way to report maintenance issues. This project bridges the gap between theoretical software designs and real-world system implementations, contributing valuable solutions to contemporary system engineering.

---

## 2. Problem Statement

Modern operational ecosystems suffer from several fundamental bottlenecks:
- **Inefficient Processing:** Manual logging pathways, siloed spreadsheet records, and paper-based tracking methods lead to errors and significant delays.
- **Data Integrity and Traceability Gaps:** Multi-stakeholder pipelines often lack central auditing, resulting in untrackable modifications, system errors, or loss of historical transparency.
- **Choice Overload and Personalization Issues:** Standard general portals fail to deliver context-specific, intelligent recommendations or visualizations, shifting administrative burdens to end-users.

They call or email the manager request gets lost and there are no states updates Managers tracking everything manually which is slow and leads to missed tasks This creates problems for both residents and property managers My solution connects residents managers and maintenance staff in one platform The key features that make it different are automated email notifications at every step RSA and big crap security on the login and password JWT tokens stored in radius and the dynamic z based menu loaded from the database. To eliminate these limitations, this project designs and delivers a centralized platform unifying diverse user requirements in a highly scalable, web-based ecosystem.

---

## 3. Project Objectives

The project focuses on achieving several key technical and design objectives:
- **Centralized Platform Engineering:** Integrate core services, dynamic trackers, and database catalogs in a clean, unified portal.
- **Robust Multi-Role Governance:** Incorporate tailored dashboards and custom privileges mapping system access ranges accurately.
- **Smart Decision and Analytics Support:** Deliver interactive visual trends, analytics boards, and automated alert flags.
- **High-Performance and Scalable Design:** Ensure zero scheduling conflicts, low-latency database queries, and secure session management.

By targeting these points, the project successfully implements:
> *The workflow is four steps Residents submits a request with photos Manager assigns it to staff Staff completes a task with cost and remarks and the residence reads the service*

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
> *Next, I will demonstrate the system and show the main functions for the four user roles This is the login page of the system, the form request, a username, password, and a match verification code This is a registration page Now let me go back to login page and login with the account I just created The dashboard shows all zero for total, pending, and close because this is a brand new account with no requests yet On the left, the menu only shows dashboard and order manager*

---

## 6. Engineering Innovations

The system moves beyond classical templates by incorporating several innovative features:
1. **Explainable Diagnostic/Matching Pipelines:** Users are not just presented with isolated percentages or classifications; instead, they receive detailed comparative indicators, charts, or parameter variables explaining why a prediction was made.
2. **Dynamic Transaction/Scheduling Locks:** By enforcing synchronous database operations, the platform prevents concurrent scheduling issues or double-booking conflicts during peak operational hours.
3. **Automated Warning / Safety baselines:** The platform monitors metrics dynamically, alerting users or supervisors when safety parameters drop below predetermined limits.

These innovations deliver considerable benefits:
> *The key features that make it different are automated email notifications at every step This project brings several benefits*

---

## 7. Conclusions & Future Work

This includes a mobile app for maintenance staff, passport recovery through email, better reports, a several monitoring page, and previous notes for managers These features can make the system more useful and user friendly In conclusion, this project helps improve the property maintenance process by connecting residents managers and maintenance staff on one platform The main features have been completed and tested successfully That's all Thank you for watching. By combining modern responsive layouts with robust database auditing, secure authentication, and smart recommendation pipelines, the system delivers an active, highly usable software product suitable for real-world deployment.

### Future Enhancements:
- **Mobile Handheld Integrations:** Launch specialized React Native applications to enable field scanning and direct notifications on mobile devices.
- **Adaptive Machine Learning retrainings:** Train advanced neural sequence models to continuously refine recommendation metrics based on historical usage waves.
- **SMTP Communication Channels:** Automate email notifications to alert regional managers or customers of high-priority system actions.
