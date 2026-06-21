# Design and Implementation of a Web-Based MRP Inventory System for Engineering Material Management

**Presenter:** Chang, Hongqian  
**Specialization:** Software Engineering (SE)  
**Project Title:** MRP Inventory System  

---

## Abstract

This project presents a customized, web-based Material Requirements Planning (MRP) Inventory System designed to address the inefficiency, weak traceability, and high commercial costs of traditional spreadsheet or paper-based material management in engineering laboratories, workshops, and small-to-medium enterprises (SMEs). Utilizing a robust three-tier client-server architecture with a React frontend, Node.js/Express backend, and MySQL database, the platform unifies material cataloging, multi-role transaction pipelines (Restock, Purchase, Take, Return), role-based access control (RBAC), and automated history logging. Key innovations include a double-path workflow logic matching transaction severity, proactive stock safety alerts, and advanced multi-conditional log auditing. This system eliminates manual tracking errors, raises operational safety thresholds, and provides a scalable, cost-effective framework ready for pre-commercial deployment.

---

## 1. Introduction and Background

In many engineering contexts, particularly within university laboratories, specialized workshops, and small to medium-sized enterprises (SMEs), inventory management is often relegated to traditional spreadsheets or manual paper records. While simple to set up, these conventional methods introduce severe operational bottlenecks:
- **Discrepancies in Real-Time Availability:** A spreadsheet may display a material as "in stock," but physical warehouse shelves tell a different story once items are taken without immediate logging.
- **Weak Traceability:** It is difficult to retroactively trace who extracted a specific material, which project consumed it, or whether the transaction was authorized.
- **Prohibitive Commercial Costs:** Off-the-shelf Material Requirements Planning (MRP) and enterprise resource planning software on the market are highly expensive and overly complex for smaller organizations.

To bridge this gap, this final-year design project presents a customized, web-based MRP Inventory System tailored for engineering material management, unifying stocks, project-level requests, and automated audit tracking in a single web platform.

---

## 2. Problem Statement

This project addresses five fundamental challenges faced by small engineering organizations:
1. **Siloed & Incomplete Material Data:** New items must track details such as supplier identity, category, warehouse partition, unit metrics, shelf life, and storage dates.
2. **Untracked Stock Movements:** Manual entry lines fail to maintain clear audit histories for restocking, issuing, or transferring supplies between different warehouse locations (e.g., Warehouse A to B).
3. **Complex Project Workflows:** Project engineers require varying pathways for requesting materials (restock, purchase, take, and return) that cannot be handled by a flat ledger.
4. **Analytic Overhead for Managers:** Keeping track of low inventory levels or calculating category-specific loss manually is time-consuming and error-prone.
5. **Lack of Governance & Access Control:** Administrators security-audit sessions, toggle inactive profiles, and strictly authorize role requests to ensure accountability.

---

## 3. Project Objectives

The project is structured around six core objectives:
- **Centralized Database:** Construct a unified repository for all material master data.
- **Robust Material Management:** Enable bulk operations (CRUD, search, Excel template-based import, and format-specific export).
- **Custom Workflow Support:** Route multiple requesting pipelines based on material transaction types.
- **Role-Based Access Control (RBAC):** Deploy a secure login mechanism with distinct dashboard interfaces mapping of account permissions.
- **Comprehensive Audit Trail:** Automatically maintain a detailed history log of all user activities and stock transfers.
- **Reporting & Business Intelligence:** Equip managers with structured dashboards and analytics to make quick, data-driven decisions.

---

## 4. System Architecture

The project employs a robust three-tier client-server architecture to ensure high performance and maintainability:

```mermaid
graph TD
    Client[React Frontend / Axios] --> |API Requests| Backend[Node.js / Express Backend]
    Backend --> |SQL Queries| DB[(MySQL Database)]
```

- **Frontend Client (Presentation Layer):** Built with **React** and utilizes **Axios** to execute HTTP requests. The frontend maintains responsive states across five different specialized dashboards.
- **Backend API (Application Layer):** Built with **Node.js** and **Express**. It handles authentication, validates requests, runs business logic for user groups, and serves as the gateway to transactions.
- **Database (Data Layer):** A relational **MySQL** database that stores schemas for user credentials, material catalogs, project request queues, movement histories, and active user sessions.

---

## 5. System Modules & Multi-Role Workflows

To mirror real-world warehouse interactions, the platform supports **five distinct user roles** with custom access profiles:

### A. System Administrator (Admin)
The highest tier of access, responsible for underlying operations.
- Direct management of user credentials and basic configurations.
- Full CRUD access to material catalogs, batch Excel imports/exports, and manual warehouse transfers.
- Oversight of session activities and authorization logs.

### B. Manager
Concentrates on high-level operational approval and analytics.
- Deletion rights for obsolete user records and direct activation of pending staff registrations.
- Reviewing and approving role elevation requests (e.g., upgrading a Warehouse Staff user to a Project Engineer).
- Review and final approval of purchasing / restocking requests.

### C. Warehouse Staff
Tasked with physical warehouse inventory maintenance.
- Facilitates stock-in and stock-out operations once a corresponding project request is validated and approved.
- Conducts stock movements and validates physical listings against system logs.

### D. Approver
Acts as an intermediary reviewer.
- Reviews material request lists submitted by project teams.
- Approves or rejects project-based material consumption requests before they are routed to the warehouse desk.

### E. Project/Product Staff
The end-users who consume database materials.
- Submits specific requests to pull physical materials from warehouse stocks.
- Details requests to return unused materials or initiates formal purchase orders for non-catalog items.
- Tracks personal request statuses (approved, pending, or rejected) and manages profile settings securely.

---

## 6. Innovations & Key Solutions

### Double-Path Workflow Logic
The system implements a split workflow process based on transaction severity:
1. **Restock & Purchase Path (Double-Review):** These requests are first audited by the *Approver* and then passed to the *Manager* for a final financial check before procurement.
2. **Take & Return Path (Automated Inventory Loop):** To speed up operations, once an engineer's request to "take" or "return" a stock item is fully authorized, the MySQL backend updates the warehouse inventory volumes automatically.

### Proactive Stock Safety Alerts
By enforcing an adjustable safety stock baseline for each item, the platform automatically triggers real-time UI notifications and dashboard warning highlights whenever a stock-out action brings an item's volume below its designated safety index.

### Advanced Analytical Auditing
Every inventory adjustment registers an immutable audit line in the history records. Users can search and filter through log entries using multi-conditional search matrices (searching by keyword, action tag such as "stock-in," or date slices) to map exact consumption trails.

---

## 7. Conclusions & Future Scope

The designed MRP Inventory System successfully bridges the gap between catalog management and task authority. By combining role-based security with custom request workflows, automatic safety alerts, and comprehensive log auditing, the system eliminates manual calculation errors and increases transparency.

### Future Enhancements
To scale this software for commercial and enterprise production, future developments will focus on:
- **Barcode & QR Integration:** Enabling mobile camera scanning for instantaneous stock-in/out logging.
- **Automated Communication Lines:** Setting up SMTP email servers to dispatch low-stock alerts and request notifications directly into user mailboxes.
- **Mobile Companion Apps:** Launching native iOS or Android versions to facilitate on-the-go stock checks directly from warehouse shelves.
- **Predictive Demand Forecasting:** Leveraging machine learning models to forecast future inventory usage based on historical consumption waves.
