# Smart Library: Image Recognition Book Lending and Catalogue System

**Presenter:** WANG, JIARUI  
**Specialization:** Intelligent Computing (IC)  
**Project Title/Focus:** Image Recognition Book Lending and Catalogue System  

---

## Abstract

To modernise traditional barcode-dependent circulation systems and resolve concurrent transaction errors in growing institutions, this project details "Smart Library," an Image Recognition Book Lending and Catalogue System. Designed around a decoupled architecture with a React and Tailwind CSS presentation frontend, a Spring Boot or Node.js web services core, and a relational MySQL database with Redis caching, the system features a deep-learning camera capture pipeline using MobileNetV2 and Flask microservices. The application includes four core modules: image acquisition utilizing standard webcams, transaction management with synchronous database locks to secure borrow/return logs under concurrent access, and search-driven catalog/announcement managers. This platform replaces vulnerable barcode labels with automated image identification, making book lending faster, more durable, and cost-effective.

---

## 1. Introduction and Background

In modern technological environments, the demand for efficient, secure, and user-centric software solutions continues to expand rapidly. For this final-year design project, **WANG, JIARUI** presents a comprehensive, production-grade application engineered to address key administrative and operational challenges. 

Hi, I'm Wongjerei metric number 165409 Welcome to my final year project smart library an image recognition lending system powered by mobile net v2 padalosar flask and mysql This project is supervised by Mr Tanfid Juan and examined by associate professor Dr. This project bridges the gap between theoretical software designs and real-world system implementations, contributing valuable solutions to contemporary system engineering.

---

## 2. Problem Statement

Modern operational ecosystems suffer from several fundamental bottlenecks:
- **Inefficient Processing:** Manual logging pathways, siloed spreadsheet records, and paper-based tracking methods lead to errors and significant delays.
- **Data Integrity and Traceability Gaps:** Multi-stakeholder pipelines often lack central auditing, resulting in untrackable modifications, system errors, or loss of historical transparency.
- **Choice Overload and Personalization Issues:** Standard general portals fail to deliver context-specific, intelligent recommendations or visualizations, shifting administrative burdens to end-users.

Kuhi Koi Let me walk you through it Ever since libraries came into existence, one challenge has always sat at their core, managing the lending and returning of books As collections grow into the thousands and tens of thousands, keeping track of every single book who borrowed it and when it's due becomes a surprisingly difficult and important problem Over the years, two main technologies emerge to solve this The first is the traditional barcode circulation system, a printed label on every book scanned at the counter. To eliminate these limitations, this project designs and delivers a centralized platform unifying diverse user requirements in a highly scalable, web-based ecosystem.

---

## 3. Project Objectives

The project focuses on achieving several key technical and design objectives:
- **Centralized Platform Engineering:** Integrate core services, dynamic trackers, and database catalogs in a clean, unified portal.
- **Robust Multi-Role Governance:** Incorporate tailored dashboards and custom privileges mapping system access ranges accurately.
- **Smart Decision and Analytics Support:** Deliver interactive visual trends, analytics boards, and automated alert flags.
- **High-Performance and Scalable Design:** Ensure zero scheduling conflicts, low-latency database queries, and secure session management.

By targeting these points, the project successfully implements:
> *Over the years, two main technologies emerge to solve this The project is built around six key objectives Beyond its technical design, Smart Library is built to create real social impact, aligning with three of the United Nations sustainable development goals Goal four, by automating the lending process, our system removes barriers and lets students access knowledge quickly, supporting lifelong learning and educational equity Goal 9, by replacing fragile barcode and labeling systems with advanced AI recognition, we offer a cost-effective solution that drives technological progress while making the most of existing infrastructure*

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
> *To provide intuitive user interfaces along with cataloging assistance Here's an overview of how the system is organized into four main modules The image acquisition module captures the book's image using a standard webcam The transaction management module automates borrowing and returning safely even under concurrent access And the catalog and communication module powers searching, recommendations, and announcements The presentation layer provides a user-friendly web interface that runs in any browser*

---

## 6. Engineering Innovations

The system moves beyond classical templates by incorporating several innovative features:
1. **Explainable Diagnostic/Matching Pipelines:** Users are not just presented with isolated percentages or classifications; instead, they receive detailed comparative indicators, charts, or parameter variables explaining why a prediction was made.
2. **Dynamic Transaction/Scheduling Locks:** By enforcing synchronous database operations, the platform prevents concurrent scheduling issues or double-booking conflicts during peak operational hours.
3. **Automated Warning / Safety baselines:** The platform monitors metrics dynamically, alerting users or supervisors when safety parameters drop below predetermined limits.

These innovations deliver considerable benefits:
> *And that gap is exactly where the need for an innovative new approach becomes clear The web interface built in Ginger 2, HTML 5, CSS3, and JavaScript, runs an auto capture algorithm in the HTML 5 canvas And in step A for a JSON result returns to the browser to confirm the loan, all in under 4 seconds Returning to the main page, I open my personal profile once more to verify the final result, and there it is Second, industry innovation*

---

## 7. Conclusions & Future Work

By developing a native mobile application, we will let users access library services anytime, anywhere, delivering true 24/7 self-service and far greater convenience And third, batch detection We plan to introduce batch multiobject detection so users can check out several books at once dramatically reducing transaction times and improving the overall experience That brings us to the end of our presentation Thank you very much for your time and attention We hope Smart Library has shown how image recognition can make book lending faster, smarter, and more accessible for everyone. By combining modern responsive layouts with robust database auditing, secure authentication, and smart recommendation pipelines, the system delivers an active, highly usable software product suitable for real-world deployment.

### Future Enhancements:
- **Mobile Handheld Integrations:** Launch specialized React Native applications to enable field scanning and direct notifications on mobile devices.
- **Adaptive Machine Learning retrainings:** Train advanced neural sequence models to continuously refine recommendation metrics based on historical usage waves.
- **SMTP Communication Channels:** Automate email notifications to alert regional managers or customers of high-priority system actions.
