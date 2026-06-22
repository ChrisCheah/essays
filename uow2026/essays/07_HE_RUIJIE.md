# Intelligent Resume Screening and Career Recommendation System (Leader Recruit)

**Presenter:** HE, RUIJIE  
**Specialization:** Software Engineering (SE)  
**Project Title/Focus:** [Leader Recruit System](https://youtu.be/2Pvzx01ZguU)

---

## 0. Abstract
This project presents **Leader Recruit**, an intelligent resume screening and career recommendation system that combines traditional recruitment functions with AI-assisted services. Job seekers can upload resumes for AI analysis, receive improvement suggestions and job recommendations, and generate interview preparation and cover-letter materials, while companies use AI-assisted tools to screen candidates and manage recruitment more efficiently. The platform serves three roles — users, companies, and administrators — supported by an AI engine, a communication module, and a data management module within a single system.

## 1. Introduction and Background
Many recruitment platforms mainly focus on posting jobs and collecting applications. However, users often do not know how to improve their resumes, and companies still spend significant time reviewing candidates manually. In a typical process, users may apply for many positions without knowing whether they are suitable, companies receive large volumes of applications, and applicants receive little career guidance before applying — all of which reduce recruitment efficiency on both sides.

The presenter's goal was not only to build a recruitment website but to create a platform that helps users improve their resumes, understand their strengths, prepare for interviews, and discover suitable opportunities, while making candidate screening and recruitment management more efficient for companies. AI is integrated into different stages of the recruitment workflow to achieve this.

## 2. Problem Statement
*(Rubric: Problem Statement)*
- **No resume guidance:** users do not know how to improve their resumes or understand their strengths.
- **Blind applications:** applicants apply to many positions without knowing whether they are suitable.
- **Manual screening overload:** companies receive large numbers of applications and spend significant effort reviewing them.
- **Limited career support:** users lack interview preparation and career direction before applying.

If unresolved, recruitment remains slow and inefficient, with poor matches between candidates and roles.

## 3. Solution
*(Rubric: Solution)*

### 3.1 Project Objectives
- Help users **improve resumes**, understand strengths/weaknesses, and prepare for interviews.
- Provide **AI-driven job recommendations** suited to each user.
- Enable companies to **screen candidates and manage recruitment** more efficiently.
- Support **multi-role workflows** (users, companies, administrators) with messaging and analytics.

### 3.2 System Architecture & Roles
The system is divided into three major roles — **users, companies, and administrators** — with an **AI engine**, a **communication (messaging) module**, and a **data management module** working together so recruitment management, AI services, messaging, and analytics operate within one system.

```mermaid
flowchart LR
    USR[Users] --> APP[Recruitment Platform]
    CMP[Companies] --> APP
    ADM[Administrators] --> APP
    APP --> AI[AI Engine: Resume Analysis, Recommendations, Job Drafts]
    APP --> MSG[Communication / Messaging Module]
    APP --> DM[Data Management & Analytics]
    DM --> DB[(Database — Bcrypt-hashed passwords)]
```

Security is enforced with **Bcrypt password hashing**, so stored passwords cannot be read directly from the database. The admin dashboard uses **ECharts** for analytics visualization.

### 3.3 System Modules & Multi-Role Workflows
- **Visitor mode:** search jobs by name, city, or company; filter by industry and salary; switch language between English and Chinese.
- **User side:** save favorite jobs, upload a resume for AI scanning and auto-fill, apply to positions, and use an AI assistant for resume analysis (scoring skills, education, and experience with summary, strengths, weaknesses, and advice), resume improvement, mock interview, career path, and cover-letter writing; manage a personal center.
- **Company side:** receive application notifications, update application status, and use an AI assistant for file analysis, job-description optimization, and job-draft generation; posted jobs are sent to the administrator for approval; view recommended/matched candidates with match scores and reasons.
- **Administrator side:** a dashboard overview (users, companies, job postings, applications, AI usage, and status distribution), review and approval of company and job information before they become visible, operation logs, and database backup/download for reliability and security.

## 4. Innovativeness & Engineering Innovation
*(Rubric: Innovativeness, Innovation and Creativity)*
- **AI resume analysis with reasoning:** the assistant extracts resume information, scores skills/education/experience, and explains its reasoning and job suggestions.
- **Collaborative-filtering job recommendation:** based on user behavior (saved and applied jobs) and job similarity, the system identifies the user's industry, job type, and skill direction to recommend suitable positions.
- **Two-sided AI matching:** on the company side, candidate matching uses resume information, skill keywords, industry relevance, and application records to produce a match score with explanation rather than random ordering.
- **AI-assisted job posting:** companies can generate and optimize job descriptions automatically before posting.
- **Controlled messaging:** users and companies must initiate contact ("say hi") before a chat thread appears, reducing unsolicited messages.

## 5. Impacts & Benefits
*(Rubric: Impacts & Benefits)*
- **Datadriven recruitment:** transforms recruitment from a manual process into a more intelligent, data-driven one.
- **Personalized support:** users receive resume feedback, recommendations, and interview preparation.
- **Faster company decisions:** AI-assisted screening and candidate matching speed up hiring.
- **Better experience:** the overall recruitment process becomes faster and more effective for both sides.
- **Broad applicability:** suitable for universities, career centers, and small businesses.

## 6. Practicality & Scalability
*(Rubric: Practicality)*
- **Single integrated system:** recruitment, AI services, messaging, and analytics operate together.
- **Security and reliability:** Bcrypt password hashing and database backup support safe, reliable operation.
- **Scalability:** the role-based design and AI engine can support more users and companies and additional AI services.
- **Constraints:** recommendation and matching quality depend on accumulated user behavior and resume data.

## 7. Entrepreneurship Opportunity
*(Rubric: Entrepreneurship Opportunity)*
- **Target market:** universities, career centers, and small businesses supporting recruitment activities.
- **Value proposition:** AI-assisted resume analysis, candidate matching, and recruitment automation in one platform.
- **Revenue model:** AI features such as resume analysis and candidate matching can be offered as premium services as more companies adopt AI technologies.

## 8. Conclusions & Future Work
Leader Recruit combines traditional recruitment with AI-assisted services for resume analysis, job recommendation, interview preparation, and candidate matching, while giving administrators oversight, analytics, security, and backup tools. It makes recruitment faster and more effective for users and companies alike.

Forward-looking opportunities indicated by the presenter include:
1. **Premium AI services** (resume analysis and candidate matching) as a revenue stream.
2. **Wider institutional adoption** across universities and career centers.
3. **Expanded AI capabilities** as adoption grows.

## 9. Quality Gate Before Finalizing
*(Rubric: Content and Clarity, Presentation Skills)*
- The essay follows the presentation's flow from problem to roles, features, recommendation logic, and administration.
- The roles, AI features, collaborative-filtering recommendation, ECharts dashboard, and Bcrypt security are taken directly from the presenter's statements and demo.
- Noisy auto-transcript terms (e.g., "collaborative filtering", "candidate matching", "operation logs") were normalized conservatively; no metrics beyond those shown were invented.
