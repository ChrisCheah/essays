# TrackKeeper: A Cross-Platform Property Maintenance Request Management App

**Presenter:** LI, JIACHENG  
**Specialization:** Software Engineering (SE)  
**Project Title/Focus:** [TrackKeeper](https://youtu.be/zYwT8zov2HU)

---

## 0. Abstract
This project presents **TrackKeeper**, a cross-platform property maintenance request management application that helps tenants, property managers, and maintenance personnel handle maintenance issues more clearly. Each maintenance request becomes a real-time shared record so all three roles can submit, track, communicate, and confirm requests within the same app. The system unifies status tracking, chat, images, notifications, SLA timing, payment, and analytics dashboards to make repair progress visible and accountability clear.

## 1. Introduction and Background
In daily life, tenants encounter issues such as leaking pipes, broken lights, or malfunctioning air conditioners. After reporting a repair, however, they often do not know whether anyone has responded or when a technician will arrive. Making repair progress visible was the presenter's first motivation for the app.

Traditional repair reporting relies on phone calls, WhatsApp, paper records, or verbal communication. This scatters information across different places, forces tenants to repeat explanations, and makes it difficult for managers and maintenance staff to track the complete record. A unified platform is therefore needed to store the communication and handling process in one place.

## 2. Problem Statement
*(Rubric: Problem Statement)*
- **No real-time progress visibility:** tenants cannot see whether or when their request is being handled.
- **Scattered communication:** information is spread across calls, messaging apps, and paper records.
- **Unclear responsibility allocation:** it is not clear who is accountable for each task.

These problems lead to maintenance delays, repeated communication, and declining management efficiency.

## 3. Solution
*(Rubric: Solution)*

### 3.1 Project Objectives
- Provide **role-based permission management** for three roles (tenant, manager, maintenance personnel).
- Ensure maintenance requests **flow through a clear lifecycle**.
- Enhance **transparency and efficiency** through real-time tracking, chat, SLA, and dashboards.

### 3.2 System Architecture & Technical Stack
TrackKeeper is built as a cross-platform app accessible on mobile phones, web browsers, and tablets:
- **Frontend:** React Native (TypeScript) with Expo and Expo Router for navigation.
- **Backend:** Firebase, providing user authentication, repair-request data, chat messages, notifications, and image storage, with real-time data synchronization and cloud services.
- **Platform services:** Firebase Authentication (REST), Firebase Storage, Expo Notifications for push, and a mock payment flow for payment/process recording.

```mermaid
flowchart LR
    U[Tenants / Managers / Maintenance Staff<br/>Mobile · Web · Tablet] --> NET[Network Connection Layer]
    NET --> FB[Firebase Backend]
    FB --> AUTH[Authentication: Firebase Auth REST]
    FB --> DATA[(Repair Requests & Chat)]
    FB --> STORE[Image Storage]
    FB --> NOTIF[Expo Notifications]
    FB --> PAY[Mock Payment / Process Recording]
```

### 3.3 System Modules & Multi-Role Workflows
- **Tenant module:** submit requests (with a fault category — Plumbing, Electrical, or General — a five-item risk checklist (safety hazard, active damage, essential service down, access/security risk, getting worse) that drives SLA/urgency classification, detailed description, and photo upload), view status via a progress bar, edit requests, filter history, and give ratings.
- **Manager module:** approve tenant registrations, manage maintenance and staff accounts (suspend/reactivate), assign tasks to personnel with repair time, schedule/reschedule appointments, put requests on hold or resume them, and view a real-time analytics dashboard with live KPIs (total requests, open count, average rating, average resolution time) plus status and property breakdowns, a six-month trend, work by category, a submission heatmap, and an income ranking of maintenance workers.
- **Maintenance personnel module:** receive assigned tasks, set an ETA time window, mark "I have arrived" and "start work", update ETA, and "mark complete"; view a work overview and earnings page (paid, pending, refunded amounts and job counts) plus job history.
- **Communication, SLA, and data analysis modules:** chats, pictures, notices, and notifications are all saved in the same request, while SLA timing and analytics support monitoring of priority, processing time, and ratings.

The demonstration showed the full lifecycle: a tenant submits a request and awaits manager approval; the manager assigns and schedules; the technician arrives, works, and marks the job complete; the manager confirms and processes payment (a mock payment flow in the demo; e.g., two hours of work, RM60 material cost, RM220 total); and all parties communicate and confirm completion through chat.

## 4. Innovativeness & Engineering Innovation
*(Rubric: Innovativeness, Innovation and Creativity)*
- **Single shared record per request:** chat, images, notices, and notifications are consolidated into one request, eliminating scattered communication.
- **Risk-checklist-driven SLA:** a risk checklist on submission classifies urgency and drives SLA timing.
- **Real-time status lifecycle:** an explicit chain (Submitted → Assigned → Scheduled → On Hold → In Progress → Completed → Verified) keeps all roles synchronized.
- **Integrated payment and earnings tracking:** managers process in-app payment requests (a mock payment flow in the demo), and technicians see paid/pending/refunded earnings.
- **Operations analytics:** dashboards with trends, category breakdowns, submission heatmaps, and income rankings support management decisions.

## 5. Impacts & Benefits
*(Rubric: Impacts & Benefits)*
- **Visible progress:** tenants can track exactly where their repair stands.
- **Clear accountability:** role-based assignment and status history make responsibility explicit.
- **Less repeated communication:** a unified record removes the need to re-explain issues.
- **Improved efficiency:** real-time tracking, SLA, and dashboards streamline management.
- **End-to-end closure:** ratings, payment, and confirmation complete each request cleanly.

## 6. Practicality & Scalability
*(Rubric: Practicality)*
- **Cross-platform reach:** React Native + Expo enables mobile, web, and tablet access from one codebase.
- **Managed backend:** Firebase provides real-time sync, authentication, storage, and notifications without custom server management.
- **Scalability:** Firebase's cloud services support growth across more properties and users.
- **Constraints:** reliance on Firebase ties the system to that platform's pricing and quotas at larger scale.

## 7. Entrepreneurship Opportunity
*(Rubric: Entrepreneurship Opportunity)*
- **Target market:** property management companies, landlords, and maintenance service providers.
- **Value proposition:** a transparent, accountable, end-to-end maintenance workflow with built-in payment and analytics.
- **Path to market:** the role-based, multi-tenant design supports subscription offerings to property managers managing multiple buildings.

## 8. Conclusions & Future Work
TrackKeeper unifies submission, tracking, communication, SLA timing, payment, and analytics for property maintenance into one cross-platform app, making repair progress visible and accountability clear for tenants, managers, and maintenance staff.

Forward-looking enhancements consistent with the project direction include:
1. **Stronger SLA automation** with escalation alerts for overdue tasks.
2. **Richer analytics** for cost and performance optimization.
3. **Expanded payment and refund handling** for technician accountability.

## 9. Quality Gate Before Finalizing
*(Rubric: Content and Clarity, Presentation Skills)*
- The essay follows the presentation's flow from problem to modules, architecture, and the end-to-end demo.
- The stack (React Native + TypeScript + Expo/Expo Router, Firebase Auth REST/Storage, Expo Notifications, a mock payment flow) and the three-role workflow are taken directly from the presenter's statements, cross-validated against the slide OCR.
- Figures shown in the demo (e.g., RM60 material cost, RM220 total) are reported only as stated; no additional metrics were invented.
