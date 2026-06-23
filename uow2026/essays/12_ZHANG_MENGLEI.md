# Web Application for Property Maintenance and Complaint Tracking

**Presenter:** ZHANG, MENGLEI  
**Specialization:** Software Engineering (SE)  
**Project Title/Focus:** [Property Maintenance Tracking](https://youtu.be/yba45An3emg)

---

## 0. Abstract
This project presents a web application for property maintenance and complaint tracking that connects residents, property managers, and maintenance staff on one platform. Residents submit maintenance requests with photos, managers assign them to staff, staff complete the work with cost and remarks, and residents rate the service before the order is closed. The system emphasizes automated email notifications at every step, strong login security, session management, and a dynamic role-based menu, addressing the lack of proper maintenance reporting and status tracking in many residential properties.

## 1. Introduction and Background
In most residential properties, tenants have no proper way to report maintenance issues. They call or email the manager, the request gets lost, and there are no status updates. Managers track everything manually, which is slow and leads to missed tasks. This creates problems for both residents and property managers.

The presenter's solution connects residents, managers, and maintenance staff in a single platform with a clear, trackable workflow and automatic notifications, so every party knows the status of each request.

## 2. Problem Statement
*(Rubric: Problem Statement)*
- **No proper reporting channel:** tenants rely on calls or emails that get lost.
- **No status updates:** residents cannot see whether or how their request is being handled.
- **Manual manager tracking:** managers track everything by hand, which is slow and error-prone.
- **Missed tasks:** without structure, maintenance tasks are forgotten or delayed.

These issues frustrate residents and reduce the efficiency of property management.

## 3. Solution
*(Rubric: Solution)*

### 3.1 Project Objectives & Workflow
The platform connects all parties through a four-step workflow:
1. **Resident submits** a request with photos.
2. **Manager assigns** it to maintenance staff.
3. **Staff completes** the task with cost and remarks.
4. **Resident rates** the service, and the order is closed.

### 3.2 System Architecture & Technical Stack
The system follows a three-tier architecture — a frontend the user interacts with, a backend handling business logic, and a database layer storing all data — with the frontend communicating with the backend through REST APIs:
- **Frontend:** Vue.js 2 with Element UI.
- **Backend:** FastAPI (Python) with the SQLAlchemy ORM, organized in a Controller-Service-DAO pattern over a 23-table relational schema and exposing REST APIs.
- **Database:** MySQL for application data.
- **Session & settings store:** Redis for login sessions and system settings (JWT tokens stored in Redis).
- **Web server / gateway:** Nginx to connect users to the system.
- **Security:** RSA and Bcrypt protection on login and passwords, with JWT-based authentication.

```mermaid
flowchart LR
    U[Resident / Manager / Staff / Admin] --> NGX[Nginx]
    NGX --> FE[Vue.js 2 + Element UI]
    FE -->|REST APIs| BE[FastAPI Backend: Controller-Service-DAO + SQLAlchemy + JWT Auth]
    BE --> RDS[(Redis: JWT Sessions & Settings)]
    BE --> DB[(MySQL: Orders, Users, Logs)]
```

### 3.3 Modules & Multi-Role Workflows
A dynamic, **role-based access control** menu is loaded from the database, so each role only sees relevant features:
- **Resident:** dashboard (total/pending/closed counts), order manager to submit requests (title, description, location, contact phone, category — one of eight: ELECTRICAL, PLUMBING, DOOR_WINDOW, HVAC, CIVIL_WORKS, PUBLIC_FACILITY, FIRE_SAFETY, OTHER — urgency level (LOW, NORMAL, URGENT, CRITICAL), and photo upload), view request details, and rate completed work (1–5 stars with comment).
- **Property manager:** dashboard of all orders, a dispatch manager with search and filtering by category, state, and date range, and request assignment (setting urgency and selecting staff).
- **Maintenance staff:** a task manager showing assigned tasks, "start" (status → in progress with recorded start time) and "end task" (entering repair cost and remarks, status → finished).
- **Admin:** user management (CRUD and search), role manager (create roles and control permissions), notice management (publish notices visible on all dashboards), operation logs, login logs (username, IP, browser, OS, success), and maintenance records.

Each step automatically sends email notifications to the relevant party, and statuses progress pending → assigned → in progress → finished → completed → closed.

## 4. Innovativeness & Engineering Innovation
*(Rubric: Innovativeness, Innovation and Creativity)*
- **Automated email notifications at every step** to speed communication between residents, managers, and staff.
- **Dynamic role-based menu** loaded from the database, so permissions and visible features are configurable.
- **Layered security:** RSA and Bcrypt for login/password protection with JWT tokens stored in Redis.
- **Full auditability:** operation logs and login logs record actions, users, IP addresses, and devices.
- **End-to-end transparency:** residents see handler, start/end times, cost, and remarks once work is done.

## 5. Impacts & Benefits
*(Rubric: Impacts & Benefits)*
- **Faster communication:** automated notifications keep everyone informed.
- **Status visibility:** residents can easily check the state of their requests.
- **Accountability:** logs and recorded costs/remarks provide full traceability.
- **Reduced manual effort:** managers assign and track requests through the system rather than by hand.
- **Sustainability alignment:** the presenter links the project to SDG 3, SDG 9, and SDG 11.

## 6. Practicality & Scalability
*(Rubric: Practicality)*
- **Deployment readiness:** the presenter states the current version is fully functional and ready for deployment, with all 10 functional test cases passing on a 100% open-source, $0-licensing stack.
- **Performance and security:** Redis-backed sessions, Nginx, and layered security support reliable operation.
- **Scalability:** the role-based design and three-tier architecture provide a foundation for multi-property support.
- **Constraints:** features such as a mobile app, password recovery, and multi-property support remain future work.

## 7. Entrepreneurship Opportunity
*(Rubric: Entrepreneurship Opportunity)*
- **Target market:** small property management companies that cannot afford expensive systems.
- **Value proposition:** a low-cost, fully functional maintenance platform with notifications and auditability.
- **Revenue model:** a monthly subscription model, with potential to grow into a SaaS platform for property management.

## 8. Conclusions & Future Work
The project improves the property maintenance process by connecting residents, managers, and maintenance staff on one platform with automated notifications, role-based access, layered security, and full auditability. The main features have been completed and tested successfully.

Forward-looking enhancements mentioned by the presenter include:
1. A **mobile app** for maintenance staff and **password recovery via email**.
2. **Support for multiple properties** toward a SaaS platform.
3. **Better reports and a monitoring page** for managers.

## 9. Quality Gate Before Finalizing
*(Rubric: Content and Clarity, Presentation Skills)*
- The essay follows the presentation's flow from problem to workflow, architecture, and the four-role demo.
- The components are confirmed against the technology-stack and architecture slides via OCR cross-validation: Vue.js 2 + Element UI, FastAPI (Python) with SQLAlchemy and a Controller-Service-DAO layering over a 23-table schema, MySQL, Redis, Nginx, JWT, RSA, and Bcrypt, plus the four-step workflow.
- The backend framework (FastAPI), previously unclear in the transcript, is now confirmed from the slide; the 10 passing test cases and SDG references follow the video.
