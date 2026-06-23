# Carbon Footprint Tracker: A Green Software Engineering Approach to Sustainable Commuting

**Presenter:** GUO, XINYUE  
**Specialization:** Software Engineering (SE)  
**Project Title/Focus:** [Carbon Footprint Tracker](https://youtu.be/Mw_oJmesik0)

---

## 0. Abstract
This project presents a **Carbon Footprint Tracker**, a mobile web application designed for sustainable commuting in Penang using a green software engineering approach. The system helps users record daily commuting activities, calculate carbon emissions and calorie expenditure, view statistics, and maintain low-carbon habits through gamification, weekly reports, and notifications. It targets ordinary commuters rather than corporate ESG reporting, focusing on low-friction interaction and repeat feedback to support real behavior change. The project aligns primarily with SDG 13 (Climate Action), alongside SDG 11 and SDG 12.

## 1. Introduction and Background
Daily commuting is part of everyday urban life, and every trip by car, motorcycle, bus, or bicycle creates a different environmental impact. However, this impact is usually invisible to ordinary commuters — people may know that low-carbon travel matters but not know how much carbon their daily transport generates. Commuting happens every day, but carbon awareness does not happen automatically.

In Penang, daily commuting relies heavily on private cars and motorcycles, making transport-related emissions a relevant local sustainability issue under **SDG 13 (Climate Action)**. Many existing carbon platforms are built for corporate ESG reporting and are too complex for ordinary commuters who simply want to track daily travel. This project therefore focuses on a simple, lightweight mobile carbon tracker for daily commuting.

## 2. Problem Statement
*(Rubric: Problem Statement)*
- **High input burden:** existing tools require detailed distance entry or multi-step forms, discouraging repeat use.
- **Wrong audience:** most platforms target corporate or organization-level reporting rather than individual commuting behavior.
- **Weak local and behavioral engagement:** generic dashboards do not reflect local commuting habits or motivate repeat use.
- **Invisible impact:** commuters cannot easily see the environmental difference between transport modes.

The challenge is not only carbon calculation but building an accessible, engaging system that helps local commuters record trips, understand their impact, and maintain sustainable habits.

## 3. Solution
*(Rubric: Solution)*

### 3.1 Project Objectives
- **Track daily commuting emissions.**
- Provide **carbon and calorie feedback** so users understand both environmental impact and health benefits.
- **Visualize commuting patterns and progress** through charts and summaries.
- **Encourage sustainable behavior** through gamification, friends, and weekly feedback.

Target users are commuters, university students, university staff, and office workers who want to understand and improve their commuting impact.

### 3.2 System Architecture & Technical Stack
The system follows a three-tier mobile web architecture and applies green software engineering principles (lightweight scheduling and avoiding unnecessary heavy processing):
- **Presentation layer:** React 19 with TypeScript and Vite — pages including home, record, friends, and profile.
- **Application layer:** Node.js with Express, providing REST APIs for authentication, records, friends, reports, notifications, and maps; the APIs are served over HTTPS with JWT, and authentication protects user-specific data.
- **Data layer:** MongoDB as the primary database (users, records, friendships, weeklyReports, notifications), with localStorage and SQL.js for recovery and offline support, a backend map proxy and geocoding service for route confirmation, and a node-cron scheduled backend process for weekly report generation.

```mermaid
flowchart LR
    U[Commuters / Students / Staff] --> PL[React 19 + TypeScript + Vite: Home, Record, Friends, Profile]
    PL -->|REST APIs over HTTPS + JWT| AL[Node.js + Express: Auth, Records, Reports, Notifications, Maps]
    AL --> CALC[Carbon & Calorie Calculation Engine]
    AL --> MAP[Map Proxy + Geocoding Service: Route Confirmation]
    AL --> DB[(MongoDB: Users, Records, Friendships, WeeklyReports, Notifications)]
    SCHED[node-cron Scheduler] --> AL
    AL --> REP[Weekly Reports & Notifications]
```

### 3.3 System Modules & Workflows
The system is divided into seven main modules:
- **User management:** registration, authentication, and profile management.
- **Commute record:** record trips using preset routes or custom routes and view commute history.
- **Carbon calculation:** computes carbon emissions and carbon savings.
- **Statistics/trends:** distribution charts, trend prediction, and summaries.
- **Gamification:** badges, points, levels and XP, streaks (e.g. 30-day and 100-day), and challenges.
- **Friends/leaderboard:** friend requests, search, and leaderboards.
- **Weekly report and notification:** automated weekly reports, feedback, and in-app notifications.

The demonstration showed login, a home dashboard (today's carbon data and recommendations), the record page with preset routes (e.g., Georgetown to a destination) and custom routes with automatic distance calculation across transport modes (petrol car, electric vehicle, carpool, motorcycle, bus, train/LRT, walking, and cycling, with electric vehicle and carpool eco-labeled as low-carbon options), a statistics page (carbon saved, total distance, trips, goal setting, transport distribution chart, commute-time heatmap, and trend/benefit charts), achievements/badges, friends and leaderboard, and a profile page with English/Chinese language switching and notification toggles.

## 4. Innovativeness & Engineering Innovation
*(Rubric: Innovativeness, Innovation and Creativity)*
- **Green software engineering approach:** lightweight, scheduled algorithms that avoid unnecessary heavy processing.
- **Dual commute logging modes:** users select precise preset routes or enter custom start/end points with automatic distance calculation, reducing input burden.
- **Combined carbon + calorie engine:** the system calculates carbon emission, carbon saving, and calorie benefit together, linking environmental and health feedback.
- **Gamified behavior reinforcement:** badges, points, levels and XP, streaks, weekly goals, and a weekly green score motivate repeat use.
- **Automated weekly feedback loop:** scheduled weekly reports and in-app notifications close the loop between recording and behavior change.

## 5. Impacts & Benefits
*(Rubric: Impacts & Benefits)*
- **Visible impact:** commuters can see and compare the carbon impact of different transport modes.
- **Dual motivation:** combined environmental and health feedback encourages greener, healthier choices.
- **Sustained engagement:** gamification, leaderboards, and weekly reports promote habit formation.
- **Local relevance:** preset Penang routes and bilingual support make the tool accessible to local users.
- **Sustainability alignment:** supports SDG 13, SDG 11, and SDG 12 by encouraging responsible commuting.

## 6. Practicality & Scalability
*(Rubric: Practicality)*
- **Lightweight and accessible:** a mobile web app with low-friction recording suits everyday repeat use.
- **Efficient by design:** green software engineering keeps processing and energy use modest.
- **Scalability:** the modular three-tier architecture supports extension to institutional dashboards and campaigns.
- **Constraints:** route and emission accuracy depend on the map proxy and calculation factors, which can be refined with more data.

## 7. Entrepreneurship Opportunity
*(Rubric: Entrepreneurship Opportunity)*
- **Target customers:** universities, sustainability offices, student departments, and organizations that want to promote low-carbon commuting.
- **Value proposition:** institutions can run green-commuting campaigns, motivate students and staff with badges and leaderboards, and generate carbon reports.
- **Revenue model:** institutional subscription combined with campaign customization packages (custom badges, leaderboard rules, rewards, and summary reports).

## 8. Conclusions & Future Work
Using green software engineering practice, the project delivers a practical, working system for sustainable commuting in Penang that combines commute recording, carbon and calorie calculation, gamification, friends, weekly reports, and notifications into one integrated mobile web system. It demonstrates how low-cost computing, analytics, and sustainable software design can be combined into a practical carbon-tracking platform.

Forward-looking enhancements mentioned by the presenter include:
1. **Campus-wide admin dashboards** for institutional campaigns.
2. **Public transport integration** and improved route processing.
3. **ESG reporting support, AI-based recognition, and reward partnerships** with university events.

## 9. Quality Gate Before Finalizing
*(Rubric: Content and Clarity, Presentation Skills)*
- The essay follows the presentation's structure from problem and gaps to modules, architecture, demo, and entrepreneurship.
- The technical stack (React 19 + TypeScript + Vite, Node.js + Express over HTTPS/JWT, MongoDB with SQL.js offline support, map proxy + geocoding service, node-cron scheduled reports) and the seven modules are taken directly from the presenter's statements, cross-validated against the slide OCR.
- Noisy auto-transcript terms (e.g., "backend map proxy", "carbon saving", "leaderboard") were normalized conservatively; SDG references and module names follow the video without invented metrics.
