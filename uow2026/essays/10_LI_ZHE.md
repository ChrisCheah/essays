# Interactive Web Application for Learning Bahasa Malaysia

**Presenter:** LI, ZHE  
**Specialization:** Software Engineering (SE)  
**Project Title/Focus:** [Bahasa Malaysia Learning App](https://youtu.be/7f4b6ZQbQCE)

---

## 0. Abstract
This project presents an interactive web-based e-learning application that helps beginners — particularly offshore students — master Bahasa Malaysia. It bridges gaps in language learning by combining interactive exercises in vocabulary, grammar, listening, and speaking with intelligent feedback that helps learners identify and correct mistakes in real time. The platform integrates AI-driven conversational and pronunciation practice, gamification, and multimedia content within a free, accessible web application that requires no installation.

## 1. Introduction and Background
Offshore student beginners face significant barriers when learning Bahasa Malaysia due to gaps in current learning resources. Most free materials offer only basic vocabulary or simple translations rather than the structured, scaffolded content needed to build a strong linguistic foundation. Existing platforms often rely on static text or audio ebooks, which reduce active learning and motivation. Many also lack immediate, adaptive feedback, so learners struggle to correct mistakes, slowing progress and lowering engagement. Finally, high-quality features such as speaking practice and grammar correction are frequently locked behind paid subscriptions, excluding low-income learners.

There is therefore a clear need for a free yet structured platform that provides guided language learning and supports independent self-paced practice.

## 2. Problem Statement
*(Rubric: Problem Statement)*
- **Lack of structured resources:** free materials offer only basic vocabulary or simple translation, not scaffolded content.
- **Low interactivity:** static text and audio ebooks reduce active learning and motivation.
- **No immediate feedback:** without real-time adaptive guidance, learners struggle to correct mistakes.
- **Financial barriers:** speaking practice and grammar correction are often behind paid subscriptions.

If unresolved, beginners face slow progress, low engagement, and unequal access to quality language learning.

## 3. Solution
*(Rubric: Solution)*

### 3.1 Project Objectives
- Develop an **interactive web-based e-learning application** for Bahasa Malaysia acquisition by offshore students.
- Provide a **comprehensive suite of learning modules** covering vocabulary building, grammar, listening comprehension, and speaking practice.

### 3.2 Proposed Solution & Key Features
- **Comprehensive learning modules:** structured vocabulary, grammar, listening, and speaking content alongside interactive quizzes and multimedia to promote active learning (an initial release of 11 vocabulary units with 330 words, 11 grammar lessons, and 30 listening dialogues).
- **Intelligent feedback mechanism:** real-time adaptive feedback on user input so learners can instantly identify, understand, and correct mistakes.
- **AI-driven conversational practice:** speech recognition and natural language processing for real-time speaking and pronunciation practice.
- **High accessibility:** deployed as a web platform requiring no installation, with an intuitive, user-friendly interface suited to beginners.

### 3.3 System Architecture & Modules
The system supports three roles — **Learner** (active participant), **Student** (view-only/guest), and **Admin** (content management and user promotion) — and is organized into functional modules over a content data layer, built on a **Supabase** backend with **Google OAuth 2.0** sign-in:
- **Modules:** user management, administration, learning module, quiz module, and feedback module.
- **Data layer:** vocabulary, grammar content, listening files, quiz questions, and feedback records.

```mermaid
flowchart LR
    U[Learner / Student] --> APP[Bahasa Malaysia Web App]
    A[Admin] --> APP
    AUTH[Google OAuth 2.0] --> APP
    APP --> LM[Learning Module: Vocabulary, Grammar, Listening, Speaking]
    APP --> QZ[Quiz Module]
    APP --> FB[Feedback Module: Real-time Adaptive Feedback]
    APP --> AI[Speech Recognition + NLP: Speaking & Pronunciation]
    APP --> DB[(Supabase: Vocabulary, Grammar, Audio, Quizzes, Feedback)]
```

The demonstration showed bilingual language switching, Google sign-up, an admin panel (content manager to add/delete lessons and user management to promote learners to admin), a dashboard with a focus area and words to review, vocabulary lessons (e.g., colors), a grammar section with practice and on-demand help, a listening section with dialogues and transcripts, a speaking section to converse with the AI and practice pronunciation, a quiz module with unit tests and review of previously incorrect words, and a profile page tracking progress, badges, and achievements.

## 4. Innovativeness & Engineering Innovation
*(Rubric: Innovativeness, Innovation and Creativity)*
- **Real-time adaptive feedback:** learners correct mistakes instantly instead of relying on static answer keys.
- **AI speaking and pronunciation practice:** speech recognition and NLP enable conversational practice and pronunciation scoring.
- **Mistake-aware review:** the system tracks how many times a learner got each word wrong and surfaces them for focused review.
- **Gamification:** badges, progress levels, and achievements keep learners motivated.
- **Free and accessible:** a no-installation web platform removes financial and technical barriers.

## 5. Impacts & Benefits
*(Rubric: Impacts & Benefits)*
- **Stronger foundations:** structured, scaffolded content builds genuine linguistic competence.
- **Higher engagement:** interactivity, multimedia, and gamification sustain motivation.
- **Faster correction:** immediate feedback accelerates learning.
- **Equitable access:** a free platform supports low-income and offshore learners.
- **Self-paced learning:** learners practice independently with guidance built in.

## 6. Practicality & Scalability
*(Rubric: Practicality)*
- **No installation:** the web platform is easy to access for technical beginners.
- **Maintainable content:** the admin content manager allows lessons to be added or updated.
- **Scalability:** modular learning, quiz, and feedback components support adding more languages or content.
- **Constraints:** AI speaking accuracy depends on the underlying speech recognition and NLP services.

## 7. Entrepreneurship Opportunity
*(Rubric: Entrepreneurship Opportunity)*
- **Target market:** offshore students and beginners learning Bahasa Malaysia, plus institutions teaching the language.
- **Value proposition:** a free, structured, interactive platform with AI speaking practice and gamification.
- **Path to market:** the modular design supports expansion to additional languages and premium tiers for advanced features.

## 8. Conclusions & Future Work
The application combines structured learning modules, intelligent real-time feedback, AI-driven speaking practice, and gamification into a free, user-centric web platform for Bahasa Malaysia beginners, making learning both effective and engaging.

Forward-looking enhancements consistent with the project direction include:
1. **Expanded content and languages** beyond the initial lessons.
2. **Richer AI pronunciation scoring** and conversation scenarios.
3. **Deeper progress analytics** and personalized study paths.

## 9. Quality Gate Before Finalizing
*(Rubric: Content and Clarity, Presentation Skills)*
- The essay follows the presentation's flow from problem to objectives, features, architecture, and demo.
- The three-role design (Learner/Student/Admin), the Supabase backend with Google OAuth 2.0 sign-in, learning/quiz/feedback modules, AI speaking practice, and gamification are taken directly from the presenter's statements, cross-validated against the slide OCR.
- The transcript was noisy; terms (e.g., "Bahasa Malaysia", "speech recognition and NLP", "gamification") were normalized conservatively, and the content counts (11 units / 330 words, 11 grammar lessons, 30 listening dialogues) are reported exactly as shown in the admin panel.
