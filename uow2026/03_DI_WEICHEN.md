# Design and Implementation of an Intelligent Academic Planning Platform

**Presenter:** Di, Weichen  
**Specialization:** Software Engineering (SE)  
**Project Title:** Intelligent Academic Planning System  

---

## Abstract

This project details the development of an Intelligent Academic Planning Platform designed to optimize course selection and academic advising in higher education, aligning with Sustainable Development Goal 4 (Quality Education). Developed on a secure three-tier stack comprising a React Single Page Application (SPA), a Spring Boot 3.1.5 backend, and a relational MySQL database with JWT/bcrypt security, the platform coordinates students, teachers, advisors, and administrators. Key features include credit weight calculators, course prerequisite validation, and automated attendance logging. The system's core innovations feature an academic risk engine that computes a multi-factor risk score to flag struggling students early, curriculum prerequisite tree node charting, and customizable career progression mapping. This platform reduces graduation delays, improves GPA performance tracking, and scales administrative efficiency.

---

## 1. Introduction and Background

In modern higher education institutions, academic planning has evolved into a highly complex, multi-dimensional decision process. When selecting courses, students are forced to simultaneously evaluate prerequisite chains, graduation benchmarks, academic workloads across semesters, course difficulty, and personal career outlooks.

Unfortunately, traditional university registration infrastructure is limited:
- **Transactional Rather Than Guidance-Oriented:** Most legacy sites are purely administrative portals designed to list open classes, register selections, and show final grades. They provide zero guidance or risk-monitoring.
- **Academic Issues:** Many students select courses blindly, resulting in prerequisite violations (which delay graduation) or excessive single-semester academic workloads (which lower GPAs).
- **Advising Bottlenecks:** Undergrad advisors must manually review transcripts and attendance data for hundreds of students, making personalized counseling difficult to scale.

To resolve these challenges, this project presents an **Intelligent Academic Planning Platform**. Aligning directly with **Sustainable Development Goal 4 (Quality Education)**, the platform equips students, teachers, and coordinators with smart decision-monitoring loops to reduce academic risks and optimize the higher education experience.

---

## 2. Platform Architecture & Role Distribution

The system adopts a modern, secure three-tier design to manage academic planning across **four key user roles**:

```mermaid
graph TD
    Client[React SPA Frontend] --> |JWT Authenticated API Requests| Backend[Spring Boot 3.1.5 REST Backend]
    Backend --> |Spring Data JPA| DB[(MySQL Database)]
```

### A. Student Panel (Personal Academic Assistant)
- **Unified Academic Dashboard:** Access GPA summaries, current credit hours, and personalized warning rates.
- **Interactive Prerequisite Tree:** View visual dependencies showing exactly what courses must be cleared to unlock future enrollments.
- **Smart Course Catalog:** View real-time semester offerings.
- **Registration Pipeline:** Enroll in courses with instant prerequisite validating, and receive flags prompting retakes for poorly-passed courses.

### B. Teacher Tools (Operational Automation)
- **Attendance Management:** Generate unique classroom sign-in QR codes or links. Students can scan them, populated into real-time tracking sheets.
- **Learning Resource Repository:** Store class syllabi, lecture notes, and slide documents for secure student downloading.
- **Grade Administration:** Input assessments, score ranges, and weighting structures to modify student GPA baselines.

### C. Advisor Panel (Decision Support)
- **Risk Monitoring Dashboard:** Filter student cohorts based on GPA decline, high workloads, or critical attendance issues.
- **Early Intervention Profile:** View individual student profiles to deliver academic guidance sessions prior to enrollment failures.

### D. Administrator (System-Wide Control)
- **Operational Management:** Oversee user accounts, configure master curriculum rules, manage semesters, set course credit weights, and edit global grades.

---

## 3. Core System Innovations

### 1. Unified Academic & Career Progression Mapping
Traditional systems focus solely on catalog codes. This platform integrates course tracking with future career paths (such as *Software Engineer* or *Data Scientist*). Choosing a route generates AI-guided course suggestions, helping students align their academic selections with industry demands.

### 2. Proactive Academic Risk Engine
Instead of analyzing academic problems retrospectively (after grades are released), the system calculates a multi-factor risk score continuously. Factors evaluated include GPA trendlines, attendance percentages, course difficulty, and active credit workloads, allowing advisors to step in with early academic support.

### 3. Interactive Curriculum Visualization
Replaces dry text-based catalog prerequisites with an interactive, node-based flowchart map. Students can visualize the structural layout of their major, mapping out how current choices unlock future classes.

### 4. End-to-End Administrative Automation
Automates checkups for enrollment rules, credit balances, grade weigh calculations, and class attendance logging. This workflow automation minimizes manual calculation errors and frees up teachers and advisors for student-facing tasks.

---

## 4. Technical Construction & Security Framework

The application is engineered with professional scalability and security standards:
- **Backend Framework:** Developed using **Spring Boot 3.1.5** to create secure, scalable RESTful APIs.
- **Data Persistence:** Relational schemas handled in **MySQL** using **Spring Data JPA**, ensuring transactional safety.
- **Security Standards:** Equipped with role-based access control (RBAC) powered by **JWT (JSON Web Token)** authentication to guard sensitive administrative and advising endpoints.
- **Cryptographic Hashing:** Student and user passwords are encrypted using **bcrypt** prior to database writes.

---

## 5. Conclusions and Future Scope

This system moves university planning from simple course lists to customized, interactive instruction. By organizing course relationships visually, offering early risk warnings, and automating administrative workflows, it reduces graduation delays and workload burnout.

### Future Enhancements
- **Machine Learning Integration:** Employs predictive ML recommendation systems to further customize student path modeling.
- **AI Virtual Advising Assistant:** Introduce an automated chatbot to resolve general student catalog questions in real time.
- **Native Mobile Support:** Launch specialized mobile applications to facilitate instant on-the-go class registrations and attendance scanning.
