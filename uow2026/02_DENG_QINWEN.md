# Web-Based Inventory and Sales Management System for Small and Medium Enterprises (SMEs)

**Presenter:** Deng, Qinwen  
**Specialization:** Software Engineering (SE)  
**Project Title:** Based Inventory and Sales Management System  

---

## Abstract

This design project introduces a centralized, web-based Inventory and Sales Management System tailored for retail small-to-medium enterprises (SMEs), addressing operational risks associated with manual logging and disjointed Excel ledgers. Built utilizing React, Tailwind CSS, Node.js, Express, and MySQL, the application integrates five distinct functional areas: inventory tracking, Point of Sale (POS) checkout, advanced reporting charts, role-based access control, and dynamic reorder alerts. Key enhancements include a specialized loss/damage tracking module to record broken or defective volumes, and a real-time POS synchronous database lock that immediately updates stock balances upon checkout. The production-ready, lightweight architecture allows seamless deployment on standard hardware, offering local retailers an effective and scalable platform to reduce clerical errors and enhance transaction traceability.

---

## 1. Introduction and Background

In the fast-paced retail and grocery environment, micro, small, and medium enterprises (SMEs) face immense day-to-day operational hurdles. These include tracking real-time product quantities, logging incoming purchases from various suppliers, and managing transactional checkpoints. 

Despite the maturity of commercial software, a vast majority of local retail shops continue to rely on manual physical notebooks or disjointed, single-computer Excel spreadsheets. These outdated mechanisms introduce considerable operational risks:
- **Human Typing/Logging Errors:** Manual input during busy checkout rushes leads to ledger discrepancies.
- **No Concurrent Access:** Static Excel files cannot synchronize across separate terminals simultaneously.
- **Poor Data Durability:** Physical notebooks can easily be damaged, misplaced, or lost, leading to untraceable sales patterns.

To resolve these difficulties, this Software Engineering design project introduces a centralized, web-based Inventory and Sales Management System tailored for retail SMEs, replacing physical tracking with automated transaction pipelines.

---

## 2. Scope and Boundaries

To guarantee simplicity and ensure maximum cost-effectiveness for small businesses, specific operational boundaries were defined:
- **Included Domains:** Perfect for standard everyday retail categories such as clothing, stationery, hardware, and office goods.
- **Excluded Domains:** Complicated fields requiring strict regulatory tracking—such as fresh food/produce or pharmaceutical medicine—are explicitly excluded, as they require costly multi-zone temperature logging and shelf-life sensors.
- **SDG Alignments:** Directly supports **SDG 8 (Decent Work and Economic Growth)** by introducing digital tools to elevate small business labor productivity, and **SDG 12 (Responsible Consumption and Production)** by incorporating a dedicated damage/waste tracking module.

---

## 3. Core System Modules

The application integrates five distinct functional areas into a cohesive ecosystem:

### 1. Inventory Management
Tracks granular product parameters (serial codes, vendor identities, pricing frameworks, and quantities on hand). It allows users to register suppliers and link them to respective products.

### 2. Point of Sale (POS) Checkout
Engages staff at cash desks. It enables direct product scanning, automatic sales tax computation, promotional discounts, and generates formatted, printable sales receipts.

### 3. Reporting and Analytics
Provides business owners with high-level operational intelligence over 12 distinct graphical charts (reporting sales volume, revenue velocities, net profit figures, and low stock trends) which can be exported directly as local spreadsheets.

### 4. User and Access Control
Configures access ranges by structuring users into System Administrators (with full ledger manipulation permissions) and Sales/Warehouse Staff (who have restricted read-only or POS-checkout boundaries).

### 5. Smart Reorder Alerts
Monitors catalog metrics dynamically. Whenever item quantities dip below predetermined critical boundaries, visual dashboard flags are raised, prompting immediate reorders.

---

## 4. Architectural and Technical Stack

The system decouples presentation from data processing by using a clean client-server architecture:
- **Frontend Layer:** Built using **React** and **Tailwind CSS**. This combination delivers ultra-fast rendering speeds and responsive interfaces, keeping checkout pages highly interactive.
- **Backend API Layer:** Utilizes **Node.js** and **Express**. This layer implements the platform's core business logic, parses multi-point transactions, and authenticates roles.
- **Data Persistence Layer:** Uses a relational **MySQL** schema. Relational integrity guarantees that processing checkouts, updating inventory counts, and printing receipts occur concurrently to eliminate double-booking mistakes during customer rushes.

---

## 5. Key Innovations

### Specialized Loss and Damage Tracker
Unlike regular catalog systems, this application includes an isolated damage recording pipeline. If an item is discovered broken or defective, staff can flag the product, subtract the broken volume from the active stock, assign write-off reasons, and compile damage profiles for manager review.

### Real-Time POS Sync Loop
The cart checkout operates on a synchronous database lock. The moment a transaction is executed, stock balances in MySQL decrement instantly. The frontend reflects this change globally, avoiding any manual lag in inventory accounting.

---

## 6. Project Evaluation and Commercial Potential

This application is engineered specifically for immediate real-world deployment (leaving the standard "academic exercise" scope behind):
- **Production-Ready Architecture:** Clean separation of frontend and backend simplifies hosting.
- **Ultra-Lightweight Profile:** Runs on standard office hardware without the need for expensive network infrastructure.
- **Commercialization Potential:** Any local mom-and-pop store can immediately install and configure this platform, connect it to standard receipt printers, and begin running business operations.
