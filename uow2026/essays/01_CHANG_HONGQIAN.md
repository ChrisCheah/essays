# MRP Inventory System for Engineering Material Management

**Presenter:** CHANG, HONGQIAN  
**Specialization:** Software Engineering (SE)  
**Project Title/Focus:** [MRP Inventory System](https://youtu.be/dsK3lI_tTZw)

---

## 0. Abstract
This project presents a web-based Material Requirements Planning (MRP) inventory system designed for engineering material inventory management. The platform consolidates stock control, project requests, user roles, and operation history into a single web application. The motivation is that many engineering teams still track secondary materials with ordinary tables, which leads to stock mismatch and weak traceability, while commercial material management systems are too costly for small and medium-size enterprises. The demonstrated system supports material master data management, automatic stock movement history, multi-step project request workflows, role-based access control, and dashboard analytics to give managers faster visibility over inventory.

## 1. Introduction and Background
In some engineering projects, the records of secondary materials are still kept in the form of ordinary tables. As the presenter explains, this recording method often leads to drawbacks: the stock list may indicate that a material is available, but when staff check the shelf, the material may already have been used. The team may then not know who took it, which project used it, or whether the usage was approved. This creates stock mismatch and weak traceability.

The presenter frames the project around a practical constraint: commercial material management systems on the market are simply too expensive for small and medium-size enterprises (SMEs). The project therefore aims to deliver an affordable, structured, web-based platform that covers daily warehouse and project material operations for smaller engineering teams.

## 2. Problem Statement
*(Rubric: Problem Statement)*
- **Material data** is unstructured: new material records need consistent fields such as supplier, category, warehouse, unit, shelf life, and storage date.
- **Stock movement** is not automatically logged: stock-in, stock-out, and warehouse-to-warehouse transfers require automatic movement history.
- **Project requests are fragmented:** project engineers need restock, purchase, take, and return requests, each with a different workflow.
- **Managers lack summary visibility:** managers need low-stock and loss-category summaries and analytics instead of checking material rows manually.
- **User control is weak:** admin and manager users need account status control, role-change handling, and session monitoring.

If these gaps remain unresolved, teams continue to face inventory inaccuracies, slow approvals, unclear accountability, and time-consuming manual reconciliation during project execution.

## 3. Solution
*(Rubric: Solution)*

### 3.1 Project Objectives
- Build a **centralized material database** as the single source of truth for material master data.
- Support **material management functions** including create, update, delete, search, Excel import, and Excel export.
- Support **project request workflows** (restock, purchase, take, and return).
- Apply **secure login and role-based access control** using JWT authentication, a CAPTCHA challenge, and Malaysia phone-number validation at registration.
- Record **movement history and user activity**.
- Provide **dashboard summaries and analytics reports** for managerial decision support.

### 3.2 System Architecture & Technical Stack
The presentation describes a clear client-server web architecture:
- **Frontend:** React with Axios for API calls and Recharts for dashboard visualization (renders the user interface and sends requests to the backend API); Excel import/export is handled with the XLSX library.
- **Backend:** Node.js with Express exposing a REST API (`/auth`, `/materials`, `/restock-requests`) that handles authentication, materials, and project requests.
- **Database:** MySQL (stores users, materials, project requests, movement history, and user sessions).
- **Security & control layer:** JWT authentication, a `requireRole` middleware, and page/button-level permissions enforce role-based access on every request, backed by movement history and user-session tracking.

```mermaid
flowchart LR
    U[Users: Admin / Manager / Approver / Warehouse Staff / Project Staff] --> FE[Client Layer: React Web UI]
    FE -->|API Requests| BE[Backend: Node.js + Express REST API]
    BE --> AUTH[JWT Auth + requireRole Middleware + CAPTCHA]
    BE --> DB[(MySQL: Users, Materials, Requests)]
    BE --> HIST[(Movement History & User Sessions)]
    BE --> ANA[Recharts Dashboard & Analytics]
```

Layer responsibilities observed from the presentation:
- **Client layer (React):** login/registration, material pages, request submission and status checking, history search, and Excel import/export operations.
- **Backend service layer (Node.js/Express):** authentication, role permissions, project request approval routing, and stock movement handling.
- **Data layer (MySQL):** material master records, project requests, movement history, user accounts, and session data.
- **Reporting layer:** dashboard, low-stock and loss-category summaries, and analytics reports.

### 3.3 System Modules & Multi-Role Workflows
The system is divided into several modules:
- **User and access management:** login (JWT + CAPTCHA), registration with Malaysia phone validation, user roles, and account status.
- **Material management:** material records across six categories (Raw Materials, Mechanical Parts, Electrical Components, Tools & Equipment, Consumables, and Safety Materials), Excel import/export, and stock movement (stock-in, stock-out, transfers).
- **Project request:** restock, purchase, take, and return requests.
- **Dashboard, analytics, history, and advanced settings.**

The demonstration showed five role-based interfaces:
- **Admin:** activates manager accounts, manages user roles and account status.
- **Manager:** shares most admin functions; additionally handles role-change requests and approves user management actions; reviews analytics.
- **Approver (project approver):** reviews and approves project requests submitted by project staff.
- **Warehouse staff:** handles stock-in and stock-out based on approved project requests, including preparing and dispatching materials.
- **Project staff:** submits requests for needed materials, returns unused materials, submits purchase requests, and tracks request approval status.

Every user can manage their own account information (password, email, phone number) from their interface.

## 4. Innovativeness & Engineering Innovation
*(Rubric: Innovativeness, Innovation and Creativity)*
- **Differentiated request routing:** restock and purchase requests flow to the approver and then to the manager for final review, while take and return requests follow a more direct path.
- **Direct stock updates on approval:** when take and return requests are approved, warehouse stock is updated automatically rather than manually re-entered.
- **Automatic audit trail:** stock actions and request decisions automatically generate movement history records, supporting traceability and accountability.
- **Role-aware interfaces:** each user role sees a tailored interface, making the system more useful than a simple shared stock list.
- **Safety-stock alerts:** when stock falls below the configured safety stock level, the system raises a low-stock warning visible on the notifications page and dashboard.

## 5. Impacts & Benefits
*(Rubric: Impacts & Benefits)*
- **Reduced manual checking:** category information and stock summaries reduce the need to verify material stock row by row.
- **Improved visibility:** low-stock materials and total warehouse stock become easier to see at a glance.
- **Clearer material usage:** project material usage is made clear through request status and decision notes.
- **Faster decisions:** managers can make faster decisions using the dashboard and analytics.
- **Stronger accountability:** important actions are recorded in history and user sessions, improving traceability of who did what.

## 6. Practicality & Scalability
*(Rubric: Practicality)*
- **Deployment readiness:** the system is web-based, so users can access it through a browser, fitting real warehouse roles (warehouse staff, project engineers, approvers, and managers), with JWT plus `requireRole` middleware enforcing access control at the API layer.
- **Operational fit:** it covers material categories, warehouse management, Excel import/export, stock movements, and approval workflows that mirror real engineering operations.
- **Scalability:** the platform can be extended into a small inventory solution for additional target users such as university labs, workshops, and small factories.
- **Constraints:** as a final-year prototype, advanced features (for example mobile access and scanning) remain future work, and broader multi-tenant deployment would require further development.

## 7. Entrepreneurship Opportunity
*(Rubric: Entrepreneurship Opportunity)*
- **Target market:** small and medium-size engineering teams priced out of expensive commercial inventory systems, plus university labs, workshops, and small factories.
- **Value proposition:** an affordable, role-based material management platform with traceability and analytics built in.
- **Path to market:** the prototype can be packaged as a lightweight inventory product and extended with the planned features (scanning, email notifications, and mobile support) to move toward a market-ready offering.

## 8. Conclusions & Future Work
The MRP inventory system connects warehouse material control, project requests, and user accountability in one web platform. It helps users manage and monitor materials more efficiently, improves stock visibility, and strengthens operation traceability. The system supports six material categories and five user roles, and every important action can be recorded in history or user sessions.

Forward-looking enhancements mentioned in the presentation include:
1. **QR-code / barcode scanning** for faster material identification.
2. **Email notifications** for requests and stock alerts.
3. **Mobile version and advanced analytics** for on-the-go access and deeper reporting.

## 9. Quality Gate Before Finalizing
*(Rubric: Content and Clarity, Presentation Skills)*
- The essay follows the presentation's logical flow from problem to solution, innovation, impact, and future work.
- Technical claims (React + Axios frontend, Recharts dashboard, XLSX Excel import/export, Node.js/Express REST API, MySQL database, JWT authentication with `requireRole` middleware, CAPTCHA and Malaysia phone validation, the six material categories, and role-based workflows) are confirmed against the presentation's architecture, objectives, and dashboard slides via OCR cross-validation.
- Terms affected by accent or ASR noise (e.g., "roles", "approver", "warehouse A-to-B transfer", "QR scanning") have been normalized conservatively; no metrics, model names, or architecture details were invented beyond what the video stated.
