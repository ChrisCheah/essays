# Smart Campus Management System (SCMS)

**Presenter:** LI, WENWEI  
**Specialization:** Software Engineering (SE)  
**Project Title/Focus:** [Smart Campus Management](https://youtu.be/DwDoO12pZ2U)

---

## 0. Abstract
This project presents the **Smart Campus Management System (SCMS)**, a web-based platform that integrates multiple campus services into a single system to improve campus operations. Instead of switching between independent platforms, students, lecturers, managers, and administrators access services through one centralized environment. Core features include QR-code attendance management, complaint handling, dashboard analytics, and real-time notifications, all governed by role-based access control. The system aligns with UN Sustainable Development Goal 4 (Quality Education) by supporting digital transformation in higher education.

## 1. Introduction and Background
Today, students and staff expect campus services to be fast, convenient, and accessible online. However, in many cases campus services are still managed through multiple independent systems, which complicates information management. As campus operations become increasingly digital, there is a growing need for a unified platform that improves efficiency and provides a better user experience.

During analysis, the presenter found that information is often scattered across different platforms, many routine tasks still require manual processing, and communication between users and administrators can be inefficient when important information is not delivered properly. These issues directly affect operational efficiency and user satisfaction. While SCMS is not a learning system itself, it helps create a more efficient educational environment, contributing to **SDG 4 (Quality Education)**.

## 2. Problem Statement
*(Rubric: Problem Statement)*
- **Scattered information:** data spread across different platforms is difficult to keep consistent.
- **Manual processing:** many routine tasks still require manual work, increasing workload and slowing operations.
- **Inefficient communication:** important information is not always delivered properly between users and administrators.
- **Fragmented access:** users must switch between multiple systems to complete campus tasks.

These issues reduce operational efficiency and user satisfaction across campus services.

## 3. Solution
*(Rubric: Solution)*

### 3.1 Project Objectives
- **Improve management efficiency** through automation and centralized services.
- **Enhance user experience** with secure access, faster communication, and better operational visibility.
- Provide a **single integrated platform** for academic and campus services.
- Maintain **security through role-based permissions** so users access only relevant functions.

### 3.2 System Architecture & Design
SCMS is a web-based platform built around a centralized architecture with a shared database serving all functional modules. It is designed for **four user roles** — students, lecturers, managers, and administrators — with **role-based access control (RBAC)** ensuring each role sees only the functions relevant to its responsibilities. Management dashboards use **ECharts** for data visualization.

```mermaid
flowchart LR
    S[Student] --> APP[SCMS Web Platform]
    L[Lecturer] --> APP
    M[Manager] --> APP
    A[Administrator] --> APP
    APP --> RBAC[Role-Based Access Control]
    APP --> MODS[Modules: Attendance, Complaints, Courses, Notifications, Analytics]
    MODS --> DB[(Centralized Shared Database)]
```

### 3.3 System Modules & Multi-Role Workflows
- **Student:** a dashboard summarizing attendance status, enrolled courses, notifications, and complaint records; course management; a schedule/timetable; QR-code attendance check-in; a billing center for course fees and payment; and complaint submission with status tracking.
- **Lecturer:** create attendance sessions and take/monitor attendance in real time, review attendance statistics to identify students with low attendance, and access the course center.
- **Manager:** a visual analytics dashboard (ECharts) for attendance statistics, complaint summaries, and operational indicators, plus the ability to reply to and update student complaints.
- **Administrator:** the highest authority — user account management, semesters, courses, classrooms, course catalogs, schedules, building/dormitory management, and publishing announcements.

The demonstration showed end-to-end data centralization: a student's QR attendance submission immediately appears to the lecturer, and a student's complaint about a classroom projector appears in the manager's interface for reply, with the status visible to the student in real time.

## 4. Innovativeness & Engineering Innovation
*(Rubric: Innovativeness, Innovation and Creativity)*
- **QR-code attendance:** replaces manual roll-call and paper sheets with digital verification stored instantly in the database, improving accuracy and reducing administrative workload.
- **Real-time cross-module centralization:** attendance and complaint data submitted by one role become immediately visible to the relevant role.
- **Transparent complaint workflow:** students track complaint progress without contacting multiple departments.
- **Analytics-driven supervision:** ECharts dashboards help managers spot trends and support decision-making.
- **Role-based unified access:** RBAC consolidates academic and campus services securely in one platform.

## 5. Impacts & Benefits
*(Rubric: Impacts & Benefits)*
- **Reduced complexity:** multiple campus services are brought into a single platform.
- **Easier access:** centralized information reduces dependency on separate systems.
- **Better visibility:** centralized management improves operational visibility and informed decision-making.
- **Faster communication:** real-time notifications speed information delivery across campus.
- **Lower workload:** automation of attendance and complaint handling reduces manual effort.

## 6. Practicality & Scalability
*(Rubric: Practicality)*
- **Modular architecture:** modules share a centralized database, keeping the system flexible and maintainable.
- **Security and flexibility:** RBAC maintains security while supporting different responsibilities.
- **Scalability:** the modular design can be customized and expanded for different organizations' needs.
- **Constraints:** advanced attendance technologies and cloud deployment remain future enhancements.

## 7. Entrepreneurship Opportunity
*(Rubric: Entrepreneurship Opportunity)*
- **Target market:** universities and educational institutions investing in digital transformation.
- **Value proposition:** an integrated, role-based management platform that centralizes campus services.
- **Path to market:** the modular architecture supports customization and expansion for different institutions as demand for integrated management solutions grows.

## 8. Conclusions & Future Work
SCMS demonstrates how modern software engineering can improve campus operations by integrating student academic services, QR-code attendance, complaint submission and tracking, lecturer attendance monitoring, manager analytics, real-time notifications, and administrator user/role management into one secure, centralized platform.

Forward-looking enhancements mentioned by the presenter include:
1. A **dedicated mobile application** for greater accessibility.
2. **AI-based assistants** and more advanced attendance technologies.
3. **Cloud deployment** for scalability and reliability.

## 9. Quality Gate Before Finalizing
*(Rubric: Content and Clarity, Presentation Skills)*
- The essay follows the presentation's flow from motivation to objectives, modules, and the multi-role demo.
- The four roles, RBAC, QR-code attendance, ECharts analytics, and centralized shared database are taken directly from the presenter's statements.
- Noisy auto-transcript terms (e.g., "RBAC", "ECharts", "billing center") were normalized conservatively; no metrics beyond those shown were invented.
