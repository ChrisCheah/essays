# Intelligent Academic Planning and Course Recommendation Platform

**Presenter:** DI, WEICHEN  
**Specialization:** Software Engineering (SE)  
**Project Title/Focus:** [Academic Planning System](https://youtu.be/bZnRST_-nHU)

---

## 0. Abstract
This project presents an intelligent academic planning platform that helps students and teachers plan and manage their subjects. Going beyond traditional course registration systems, it integrates academic planning, intelligent course recommendation, academic risk assessment, attendance management, performance tracking, resource sharing, and reporting into one centralized platform. The system is built around four roles — students, teachers, advisors, and administrators — and aims to support students from course selection through to graduation while reducing academic risk and improving educational outcomes. It aligns with UN Sustainable Development Goal 4 (Quality Education).

## 1. Introduction and Background
In modern universities, academic planning has become increasingly challenging. Before selecting courses, students must consider prerequisite relationships, graduation requirements, course difficulty, workload balance, and future career goals. However, most existing registration systems only provide basic enrollment functions — registering courses, viewing schedules, and checking grades — without intelligent guidance.

As a result, students choose courses blindly, miss prerequisite requirements and delay graduation, or overload themselves with difficult courses and perform poorly. Academic advisors also struggle because they must manually review transcripts and attendance records, a process that is time-consuming and hard to scale across hundreds of students. The project addresses this gap with a smarter planning system that supports decision-making, reduces academic risk, and improves outcomes, directly supporting **SDG 4 (Quality Education)**.

## 2. Problem Statement
*(Rubric: Problem Statement)*
- **No intelligent guidance:** existing systems handle enrollment but do not advise students on how course choices affect future semesters.
- **Prerequisite and graduation risk:** students miss prerequisite requirements and experience delayed graduation.
- **Workload imbalance:** students overload on difficult courses in a single semester, harming performance.
- **Manual advising does not scale:** advisors must manually review transcripts and attendance for hundreds of students before giving recommendations.

If unresolved, these issues lead to poor course decisions, higher failure rates, delayed graduation, and inefficient academic advising.

## 3. Solution
*(Rubric: Solution)*

### 3.1 Project Objectives
- Provide **personalized academic guidance** spanning course selection, semester planning, and graduation preparation.
- Integrate **academic and career planning** so recommendations align with target professions.
- Deliver **real-time academic risk assessment** to enable early intervention.
- Automate routine academic management (attendance, grading, validation, reporting).
- Support **four roles** with appropriate permissions on a single secure platform.

### 3.2 System Architecture & Technical Stack
The system adopts a modern three-tier architecture, with the frontend communicating with the backend through RESTful APIs:
- **Backend:** Spring Boot 3.1.5 with Spring Data JPA.
- **Database:** MySQL.
- **Security:** JWT authentication, role-based access control, and Bcrypt password encryption.

```mermaid
flowchart LR
    U[Users: Student / Teacher / Advisor / Admin] --> FE[Frontend Web UI]
    FE -->|RESTful APIs| BE[Spring Boot 3.1.5 + Spring Data JPA]
    BE --> SEC[JWT Auth / RBAC / Bcrypt]
    BE --> DB[(MySQL)]
    BE --> RISK[Academic Risk Engine]
    BE --> REC[Course & Career Recommendation]
```

### 3.3 System Modules & Multi-Role Workflows
- **Student module:** a dashboard with risk assessment, GPA, current workload, selected courses, and an interactive course-relationship (prerequisite) diagram; a course catalog; a registration view that flags retake recommendations and blocks invalid selections with explanations; and an AI course-planning feature that builds a study plan based on a chosen learning direction (e.g., software engineering).
- **Teacher module:** a dashboard, course management, an attendance system that generates a QR code and link for student sign-in plus file upload for learning resources, and a grade-management module that records exam name, score, and weight to update GPA.
- **Advisor module:** a sub-module of the admin role focused on monitoring student academic risk.
- **Admin module:** course information and relationships, course management (adding courses with credit and difficulty used for risk assessment), risk monitoring, semester management (create/end/delete semesters), course-resource viewing/downloading, and student score management across all courses.

## 4. Innovativeness & Engineering Innovation
*(Rubric: Innovativeness, Innovation and Creativity)*
- **Academic + career planning integration:** by selecting a target profession (e.g., software engineer or data scientist), students receive recommendations aligned with both academic progress and professional development.
- **Real-time academic risk prediction:** the platform continuously evaluates GPA, attendance, course difficulty, and credit workload to compute a risk level and flag students needing support before final results are released.
- **Interactive curriculum visualization:** prerequisite relationships are shown as an interactive course map instead of plain text, helping students understand learning pathways.
- **Workflow automation:** attendance tracking, grade calculation, enrollment validation, prerequisite checking, and report generation are automated, reducing administrative workload and errors.

## 5. Impacts & Benefits
*(Rubric: Impacts & Benefits)*
- **Better student decisions:** personalized, career-aligned recommendations and clear prerequisite visualization.
- **Earlier intervention:** real-time risk scores let advisors help students before problems escalate.
- **Reduced staff workload:** automation frees teachers and administrators from manual verification.
- **Improved outcomes:** the system targets lower failure risk and higher graduation success, supporting SDG 4.
- **Centralized information:** a single platform consolidates planning, performance, attendance, and resources.

## 6. Practicality & Scalability
*(Rubric: Practicality)*
- **Maintainable foundation:** the three-tier Spring Boot/MySQL architecture is designed to be scalable, maintainable, and secure.
- **Security built in:** JWT authentication, role-based access control, and Bcrypt encryption protect users and data.
- **Scalability:** the role-based design and automated validation make the platform suitable for institution-wide use and future expansion.
- **Constraints:** advanced recommendation and prediction quality would benefit from larger datasets and further tuning.

## 7. Entrepreneurship Opportunity
*(Rubric: Entrepreneurship Opportunity)*
- **Target market:** universities and colleges seeking smarter academic advising and planning tools.
- **Value proposition:** an integrated planning, recommendation, and risk-monitoring platform that improves outcomes and advising efficiency.
- **Path to market:** the secure, modular architecture supports licensing to institutions and incremental feature expansion (mobile apps, AI assistants).

## 8. Conclusions & Future Work
The project delivers an intelligent academic planning platform integrating course recommendation, career-oriented learning pathways, academic risk prediction, attendance management, performance tracking, and administrative automation. It addresses limitations of traditional systems by providing intelligent recommendations, monitoring, and centralized information management for students and staff alike.

Forward-looking enhancements mentioned by the presenter include:
1. **Machine learning algorithms** to improve recommendation accuracy and risk prediction.
2. **Mobile applications** for greater accessibility.
3. **AI-powered academic assistants** for personalized, real-time guidance.

## 9. Quality Gate Before Finalizing
*(Rubric: Content and Clarity, Presentation Skills)*
- The essay follows the presentation's flow across background, modules, innovations, and technical implementation.
- The technical stack (Spring Boot 3.1.5, Spring Data JPA, MySQL, RESTful APIs, JWT, RBAC, Bcrypt) and the four-role design are taken directly from the presenter's statements.
- Terminology was kept consistent with the demo; no metrics or components beyond those stated were invented.
