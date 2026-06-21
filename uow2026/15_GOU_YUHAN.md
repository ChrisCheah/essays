# Real-Time Embedded Plant Pathology Diagnostics and Smart IoT Agriculture Platform

**Presenter:** GOU, YUHAN  
**Specialization:** Intelligent Computing (IC)  
**Project Title/Focus:** Real-Time Embedded Plant Pathology Diagnostics and Smart IoT Agriculture Platform  

---

## Abstract

This project details a production-grade, Real-Time Embedded Plant Pathology Diagnostics and Smart IoT Agriculture Platform designed to replace slow and costly manual crop disease detection. Integrating advanced edge-computing and deep learning, the platform utilizes Raspberry Pi cameras and a quantized MobileNet neural network running via a Flask-based Python microservice to classify crop leaf rust, mildew, and spots in under 200ms. These edge diagnostics register in a decoupled web architecture utilizing a React/Tailwind frontend, Node.js/Express server API, and MySQL/MongoDB storage with Redis caching. The platform also plots real-time environmental IoT sensor telemetry (soil moisture, temperature, humidity), empowering agronomists and farmers to monitor trends, cooperate on visual leaf Catalogs, and predict pathogen risk outbreaks proactively before visual crop damage occurs.

---

## 1. Introduction and Background

In modern technological environments, the demand for efficient, secure, and user-centric software solutions continues to expand rapidly. For this final-year design project, **GOU, YUHAN** presents a comprehensive, production-grade application engineered to address key administrative and operational challenges. 

Hello everyone, my name is Gou Yuhan Today I present my final year project, a Deep Learning Plant Pathology and Smart IoT Agriculture Platform In traditional farming, plant disease recognition relies on manual expertise which is slow and costly Our solution utilizes Raspberry Pi crop cameras to capture leaf details, using a quantized MobileNet deep neural network to classify leaf rust, mildew, and spots under 200ms. This project bridges the gap between theoretical software designs and real-world system implementations, contributing valuable solutions to contemporary system engineering.

---

## 2. Problem Statement

Modern operational ecosystems suffer from several fundamental bottlenecks:
- **Inefficient Processing:** Manual logging pathways, siloed spreadsheet records, and paper-based tracking methods lead to errors and significant delays.
- **Data Integrity and Traceability Gaps:** Multi-stakeholder pipelines often lack central auditing, resulting in untrackable modifications, system errors, or loss of historical transparency.
- **Choice Overload and Personalization Issues:** Standard general portals fail to deliver context-specific, intelligent recommendations or visualizations, shifting administrative burdens to end-users.

It integrates environmental sensor telemetry such as soil moisture, ambient temperature, and humidity, plotting them in beautiful React dashboards This allows agronomists and farmers to collaborate, view historical telemetry, and predict mold or disease risk factor outbreaks before visual symptoms arise The system is built on a scalable web architecture using React, Node js, Express, a Python Flask model microservice, MySQL, and MongoDB for leaf photo catalogs. To eliminate these limitations, this project designs and delivers a centralized platform unifying diverse user requirements in a highly scalable, web-based ecosystem.

---

## 3. Project Objectives

The project focuses on achieving several key technical and design objectives:
- **Centralized Platform Engineering:** Integrate core services, dynamic trackers, and database catalogs in a clean, unified portal.
- **Robust Multi-Role Governance:** Incorporate tailored dashboards and custom privileges mapping system access ranges accurately.
- **Smart Decision and Analytics Support:** Deliver interactive visual trends, analytics boards, and automated alert flags.
- **High-Performance and Scalable Design:** Ensure zero scheduling conflicts, low-latency database queries, and secure session management.

By targeting these points, the project successfully implements:
> *Our solution utilizes Raspberry Pi crop cameras to capture leaf details, using a quantized MobileNet deep neural network to classify leaf rust, mildew, and spots under 200ms It integrates environmental sensor telemetry such as soil moisture, ambient temperature, and humidity, plotting them in beautiful React dashboards This allows agronomists and farmers to collaborate, view historical telemetry, and predict mold or disease risk factor outbreaks before visual symptoms arise The system is built on a scalable web architecture using React, Node js, Express, a Python Flask model microservice, MySQL, and MongoDB for leaf photo catalogs*

---

## 4. System Architecture & Technical Stack

To isolate computational workloads from standard web transactions while ensuring top-tier reliability under load, the platform employs a decoupled, multi-tier system layout:

```mermaid
graph TD
    Client[React/Tailwind Presentation Layer] --> |Asynchronous API REST Calls| Server[Core Web Services Controller]
    Server --> |Structured Schemas / Cache| DB[(Database / Caching Layer)]
```

- **Presentation Layer (Frontend):** Configured with modern frontend technologies including **Raspberry Pi/Jetson Nano**, styled with **Tailwind CSS**. State handlers execute dynamic UI transitions and coordinate visual reporting charts.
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
> *It integrates environmental sensor telemetry such as soil moisture, ambient temperature, and humidity, plotting them in beautiful React dashboards*

---

## 6. Engineering Innovations

The system moves beyond classical templates by incorporating several innovative features:
1. **Explainable Diagnostic/Matching Pipelines:** Users are not just presented with isolated percentages or classifications; instead, they receive detailed comparative indicators, charts, or parameter variables explaining why a prediction was made.
2. **Dynamic Transaction/Scheduling Locks:** By enforcing synchronous database operations, the platform prevents concurrent scheduling issues or double-booking conflicts during peak operational hours.
3. **Automated Warning / Safety baselines:** The platform monitors metrics dynamically, alerting users or supervisors when safety parameters drop below predetermined limits.

These innovations deliver considerable benefits:
> *This allows agronomists and farmers to collaborate, view historical telemetry, and predict mold or disease risk factor outbreaks before visual symptoms arise The system is built on a scalable web architecture using React, Node js, Express, a Python Flask model microservice, MySQL, and MongoDB for leaf photo catalogs*

---

## 7. Conclusions & Future Work

In traditional farming, plant disease recognition relies on manual expertise which is slow and costly Our solution utilizes Raspberry Pi crop cameras to capture leaf details, using a quantized MobileNet deep neural network to classify leaf rust, mildew, and spots under 200ms It integrates environmental sensor telemetry such as soil moisture, ambient temperature, and humidity, plotting them in beautiful React dashboards This allows agronomists and farmers to collaborate, view historical telemetry, and predict mold or disease risk factor outbreaks before visual symptoms arise The system is built on a scalable web architecture using React, Node js, Express, a Python Flask model microservice, MySQL, and MongoDB for leaf photo catalogs. By combining modern responsive layouts with robust database auditing, secure authentication, and smart recommendation pipelines, the system delivers an active, highly usable software product suitable for real-world deployment.

### Future Enhancements:
- **Mobile Handheld Integrations:** Launch specialized React Native applications to enable field scanning and direct notifications on mobile devices.
- **Adaptive Machine Learning retrainings:** Train advanced neural sequence models to continuously refine recommendation metrics based on historical usage waves.
- **SMTP Communication Channels:** Automate email notifications to alert regional managers or customers of high-priority system actions.
