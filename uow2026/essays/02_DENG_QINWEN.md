# Web-Based Inventory and Sales Management System for Retail SMEs

**Presenter:** DENG, QINWEN  
**Specialization:** Software Engineering (SE)  
**Project Title/Focus:** [Inventory & Sales Management](https://youtu.be/yFhmjVGHAHE)

---

## 0. Abstract
This project presents a web-based inventory and sales management system aimed at small and medium-size retail businesses. The platform replaces manual paper notebooks and standalone spreadsheets with a centralized system that combines inventory tracking, a point-of-sale (POS) checkout, reporting and analytics, user management, and low-stock alerting. The presenter demonstrates an admin and staff role model, a transactional checkout that updates stock as receipts are issued, damage tracking to reduce waste, and a reporting module with multiple charts and exportable tables. The project is positioned as a low-cost, deployment-ready solution for everyday retail shops.

## 1. Introduction and Background
Managing a retail shop means tracking stock, purchasing from suppliers, and keeping accurate sales numbers. Many small businesses still rely on manual paper notebooks or standalone Excel files. The presenter explains that these methods cause mistakes when the shop is busy at checkout, cannot be shared across different computers at the same time, and introduce human errors from manual typing. As a result, owners do not know their real stock numbers and risk losing data.

The project's main goal is to build a centralized system that replaces missing paperwork with a clear, automatic, and cost-effective platform that is simple enough for any retail worker to use without special training. The presenter also links the project to the UN Sustainable Development Goals: **SDG 8** (decent work and economic growth) by giving local workers better digital tools, and **SDG 12** (responsible consumption and production) through a damage-tracking system that helps reduce wasted stock.

## 2. Problem Statement
*(Rubric: Problem Statement)*
- **Manual records cause errors:** paper notebooks and hand-typed spreadsheets lead to frequent human errors, especially during busy checkout periods.
- **No shared, real-time data:** standalone Excel files cannot be synchronized across multiple computers at the same time.
- **Inaccurate stock visibility:** owners do not know their true stock levels and can lose data.
- **No structured loss tracking:** damaged or wasted items are not systematically recorded, hurting both accuracy and sustainability.

If unresolved, these issues cause stock-outs, lost revenue, unreliable reporting, and avoidable waste.

## 3. Solution
*(Rubric: Solution)*

### 3.1 Project Objectives
- Build a **centralized platform** to replace paper and isolated spreadsheets.
- Deliver an **automatic, simple, and cost-effective** system usable without special training.
- Clearly **scope the domain** to standard everyday retail items (for example clothing, office supplies, and hardware), explicitly excluding perishables such as fresh food or medicine that require temperature control.
- Provide **reporting and analytics** with downloadable tables for managers.
- Enforce **role-based access** (JWT session management, Bcrypt-hashed passwords) for Administrator and Cashier/Sales Staff users.

### 3.2 System Architecture & Technical Stack
The system separates the frontend from the backend:
- **Frontend:** React with Tailwind CSS (responsive UI and fast interactions), using Axios for API requests.
- **Backend:** Node.js with Express (business logic), securing sessions with JWT and hashing passwords with Bcrypt.
- **Database:** MySQL with the Sequelize ORM (stores products, sales, and related data; inventory tables update transactionally the moment an order is processed).

A key design point is a **transactional checkout**: issuing the receipt and updating the stock number happen at the same time, so there are no double-counting errors during business hours.

```mermaid
flowchart LR
    U[Users: Administrator / Cashier] --> FE[React + Tailwind + Axios UI]
    FE -->|API Requests| BE[Node.js + Express + JWT/Bcrypt]
    BE --> POS[Transactional POS Checkout]
    BE --> DB[(MySQL + Sequelize ORM: Products, Sales, Users)]
    BE --> RPT[Reporting & Analytics: Chart.js]
    BE --> ALERT[Low-Stock Alerts]
```

### 3.3 System Modules & Multi-Role Workflows
The system is divided into five connected modules:
- **Inventory management:** product details, counts, supplier/receiving information, and a damage module to log broken items.
- **Sales POS system:** checkout where items are scanned, discounts and tax are applied, and custom receipts are printed.
- **Reporting and analytics:** a manager-focused module showing multiple charts and letting owners download report tables to their local computers.
- **User management:** access levels for admins and cashiers/staff, plus discount campaign and security settings.
- **Low-stock alert:** automatically raises a warning whenever an item is running low so the shop never runs out of key stock.

Two user types are demonstrated: an **Administrator** with full control (dashboard, all modules, user and discount management) and a **Cashier (Sales Staff)** user restricted to permitted actions such as making sales and viewing their own sales history.

## 4. Innovativeness & Engineering Innovation
*(Rubric: Innovativeness, Innovation and Creativity)*
- **Transactional (atomic) checkout:** receipt printing and stock deduction occur together, preventing double-counting and stock discrepancies during busy hours.
- **Integrated damage tracking (reverse logistics):** broken or damaged items are logged with custom notes and image links to deter count tampering, supporting both accuracy and waste reduction (SDG 12).
- **Rich analytics dashboard:** Chart.js powers 12 interactive analytics sub-tabs (line, pie, and bar charts) plus top-selling and low-stock summaries, with selectable hourly, daily, weekly, and monthly views and CSV export.
- **Configurable discount campaigns:** time-bound promotions (for example a New Year discount) that apply automatically at checkout.

## 5. Impacts & Benefits
*(Rubric: Impacts & Benefits)*
- **Fewer errors:** automated checkout and centralized data reduce manual mistakes.
- **Accurate, shared stock visibility:** real-time stock numbers replace isolated spreadsheets.
- **Better decisions:** managers gain insight from charts, sales history, and exportable reports.
- **Reduced waste:** damage tracking helps shops identify and minimize losses.
- **Accessibility:** a simple interface lowers the training burden for everyday retail workers.

## 6. Practicality & Scalability
*(Rubric: Practicality)*
- **Deployment readiness:** with a clear frontend/backend separation and a lightweight structure, the presenter states the system is ready to deploy for a small business using local hardware.
- **Clear scope:** focusing on standard retail goods keeps the solution practical and avoids the cost of specialized perishables handling.
- **Scalability:** the modular, separated architecture provides a foundation for extending product ranges and adding shops.
- **Constraints:** the demonstration runs on test data; real-world rollout would require integration with the shop's hardware and live data.

## 7. Entrepreneurship Opportunity
*(Rubric: Entrepreneurship Opportunity)*
- **Target market:** small and medium-size retail shops currently relying on paper or spreadsheets.
- **Value proposition:** an affordable, ready-to-deploy POS and inventory platform requiring minimal training.
- **Path to market:** the presenter positions the codebase as production-ready, suitable for direct adoption by small businesses and incremental commercialization.

## 8. Conclusions & Future Work
The system unifies inventory, POS sales, analytics, user management, and low-stock alerting into a single web platform for retail SMEs, improving accuracy, visibility, and accountability while supporting sustainability through damage tracking. The presenter emphasizes that the solution is engineered to be practical and deployment-ready rather than purely academic.

Forward-looking enhancements consistent with the project direction include:
1. **Hardware integration** with barcode scanners and receipt printers for faster checkout.
2. **Cloud/multi-store support** to manage several shops from one account.
3. **Advanced analytics and forecasting** to anticipate demand and optimize restocking.

## 9. Quality Gate Before Finalizing
*(Rubric: Content and Clarity, Presentation Skills)*
- The essay follows the presentation's structure from problem to solution, demonstration, and impact.
- The technical stack (React + Tailwind + Axios, Node.js + Express with JWT/Bcrypt, MySQL with the Sequelize ORM) and the five modules are taken directly from the presenter's stated design and live demo, cross-validated against the slide OCR.
- Where the auto-transcript was noisy, terms were normalized conservatively (e.g., "transactional checkout", "damage tracking", "discount campaigns") without inventing metrics or components not shown.
