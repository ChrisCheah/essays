# InTrip: Intelligent AI Multi-Agent Travel Booking scrapbooking Assistant

**Presenter:** LUO, LIUJIA  
**Specialization:** Intelligent Computing (IC)  
**Project Title/Focus:** Intelligent AI Multi-Agent Travel Booking scrapbooking Assistant  

---

## Abstract

To eliminate the friction and choice overload of switching across multiple flight, hotel, map, and ticketing platforms during trip planning, this project presents "InTrip," an Intelligent AI Multi-Agent Travel Booking and Scrapbooking Assistant. Developed using a Vite and Tailwind CSS presentation frontend, a dual-agent orchestrator backend (built around a collaborative web controller), MySQL/MongoDB database, and Redis cache, the platform translates conversational travel intents into fully structured travel scrapbooks. Key innovations feature an orchestrator layer that handles additive trip revisions natively, normalizes live provider data, ranks optimal candidates, and maintains transparent fallback boundaries. These elements coordinate with an integrated sqlite caching schema to turn traditional dry itineraries into interactive, memory-aware, and booking-ready portfolios that streamline cross-site trip coordination.

---

## 1. Introduction and Background

In modern technological environments, the demand for efficient, secure, and user-centric software solutions continues to expand rapidly. For this final-year design project, **LUO, LIUJIA** presents a comprehensive, production-grade application engineered to address key administrative and operational challenges. 

Um hello everyone my name is Lulu Ja and this is my C45W intelligent computing major project and I'm from USM and my project name is in which is an AI automatic booking agent So the core idea is to reduce the friction of planning and prepping a trip across many separate websites and applications and turn that process into one traceable revisable and booking ready travel scrapbook So this video first explain the user problem then the architecture the live product flow the evaluation evidence and the pre-commercialization opportunity Before showing the demo I want to explain why this system was designed as a dual Asian architecture rather than a single inter nar chatbot. This project bridges the gap between theoretical software designs and real-world system implementations, contributing valuable solutions to contemporary system engineering.

---

## 2. Problem Statement

Modern operational ecosystems suffer from several fundamental bottlenecks:
- **Inefficient Processing:** Manual logging pathways, siloed spreadsheet records, and paper-based tracking methods lead to errors and significant delays.
- **Data Integrity and Traceability Gaps:** Multi-stakeholder pipelines often lack central auditing, resulting in untrackable modifications, system errors, or loss of historical transparency.
- **Choice Overload and Personalization Issues:** Standard general portals fail to deliver context-specific, intelligent recommendations or visualizations, shifting administrative burdens to end-users.

The starting point of the project is a very common travel booking situation A user may only think I want a shopping trip from pin next month The first they think is opening the apps and searching which is the real world travel behavior problem In reality, planning a trip means switching between flight search, hotel platforms, maps, restaurant pages, activity ticket, websites, and sometimes transport tools The user has to compute prices, times, locations, reviews, and booking conditions, then gathers all these details back If they change one preference such as making the hotel more luxurious or adding a natural stop, they often need to repeat the search again. To eliminate these limitations, this project designs and delivers a centralized platform unifying diverse user requirements in a highly scalable, web-based ecosystem.

---

## 3. Project Objectives

The project focuses on achieving several key technical and design objectives:
- **Centralized Platform Engineering:** Integrate core services, dynamic trackers, and database catalogs in a clean, unified portal.
- **Robust Multi-Role Governance:** Incorporate tailored dashboards and custom privileges mapping system access ranges accurately.
- **Smart Decision and Analytics Support:** Deliver interactive visual trends, analytics boards, and automated alert flags.
- **High-Performance and Scalable Design:** Ensure zero scheduling conflicts, low-latency database queries, and secure session management.

By targeting these points, the project successfully implements:
> *First, a taxon plan does not solve the cross-ite comparison problem because the user still has to verify flights, hotels, restaurant, activities, and rules elsewhere The report defines four major objectives In the implementation these objectives become the actual system layers, front end flow and harness test Explore more customizable packages to target customers*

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
> *In reality, planning a trip means switching between flight search, hotel platforms, maps, restaurant pages, activity ticket, websites, and sometimes transport tools This is the scrapbook interface Now I will switch from the slides to the product interface So the same chat box becomes the revision interface So behind the interface, the orchestra trader treats this as an additive revision to the current scrapbook, not as the new unrelated search For example, for the soma in our internar, the agent read the scrapbook schedule, recognize is as a dinner reservation, prepares the booking payload and opens the reservation page*

---

## 6. Engineering Innovations

The system moves beyond classical templates by incorporating several innovative features:
1. **Explainable Diagnostic/Matching Pipelines:** Users are not just presented with isolated percentages or classifications; instead, they receive detailed comparative indicators, charts, or parameter variables explaining why a prediction was made.
2. **Dynamic Transaction/Scheduling Locks:** By enforcing synchronous database operations, the platform prevents concurrent scheduling issues or double-booking conflicts during peak operational hours.
3. **Automated Warning / Safety baselines:** The platform monitors metrics dynamically, alerting users or supervisors when safety parameters drop below predetermined limits.

These innovations deliver considerable benefits:
> *This is where the two caller and two server convert subtask into shima safe provider cost normalize results and an explicit status The scrapbook is designed to be more than separated result cards Now I would like to show the booking boundaries because this is where the project is different from a normal internary generator For activity booking, the boundaries is different So second the execution layer is not just calling the APIs it normalizes the live provider data reuses local escqite results ranks candidates and keeps explicit no silent fallback errors*

---

## 7. Conclusions & Future Work

To conclude, Intwin proves that the AI travel assistant booking system can be more than the internet generator It can be chatdriven, visually reviewable, memory aware, and booking ready while still preserving safety boundaries and traceability The final value is not only the generated trip The value is the control over workflow from VA intention to a usable booking preparation state Thank you And that's all it's my presentation. By combining modern responsive layouts with robust database auditing, secure authentication, and smart recommendation pipelines, the system delivers an active, highly usable software product suitable for real-world deployment.

### Future Enhancements:
- **Mobile Handheld Integrations:** Launch specialized React Native applications to enable field scanning and direct notifications on mobile devices.
- **Adaptive Machine Learning retrainings:** Train advanced neural sequence models to continuously refine recommendation metrics based on historical usage waves.
- **SMTP Communication Channels:** Automate email notifications to alert regional managers or customers of high-priority system actions.
