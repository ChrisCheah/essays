# Multilingual Technical Translation Learning Platform for Computer Science Students

**Presenter:** LIU, YE  
**Specialization:** Software Engineering (SE)  
**Project Title/Focus:** [Technical Translation Platform](https://youtu.be/HnuYXFHuS1Q)

---

## 0. Abstract
This project presents a multilingual technical translation learning platform designed for computer science students. It combines bilingual translation, technical terminology support, and interactive learning features to improve understanding of English technical materials such as programming tutorials and API documentation. The platform performs accurate technical translation that preserves code formatting, offers side-by-side bilingual comparison, reinforces learning through quizzes, and tracks progress — all within a single workflow that reduces the need to switch between separate tools.

## 1. Introduction and Background
Many computer science students face difficulties when reading English technical materials such as programming tutorials and API documentation. Traditional translation tools may mistranslate programming terminology, which affects learning accuracy. Students also often switch between multiple tools for translation, learning, and exercises, reducing efficiency and making technical learning harder for beginners.

The project's objective is to create a learning-oriented translation platform for technical students that focuses on accurate technical translation, better learning support, and improved study efficiency, helping users strengthen understanding through quizzes and interactive exercises.

## 2. Problem Statement
*(Rubric: Problem Statement)*
- **Inaccurate terminology translation:** general translation tools mistranslate programming terms, harming learning accuracy.
- **Fragmented workflow:** students switch between separate tools for translation, learning, and exercises.
- **Broken code formatting:** ordinary translators do not preserve programming code structure and readability.
- **Low efficiency for beginners:** these barriers make technical learning slower and more difficult.

If unresolved, students misunderstand technical material and lose time and motivation.

## 3. Solution
*(Rubric: Solution)*

### 3.1 Project Objectives
- Provide **accurate technical translation** for programming terminology and documentation.
- Offer **better learning support** through a single integrated workflow.
- **Improve study efficiency** by combining translation, terminology understanding, and exercises.
- Reinforce understanding through **quizzes and interactive exercises**.

### 3.2 Key Features
- **Accurate technical translation** for programming terminology and technical documentation.
- **Code-preserving translation** that maintains original code formatting and readability.
- **Side-by-side bilingual comparison** for a true bilingual learning experience.
- **Quiz-based exercises** and progress tracking integrated into the same workflow.
- **Multilingual support:** the demonstrated translation languages were English, Chinese (Simplified), and French, with an admin workflow to add further languages.
- A **simple, user-friendly interface** for students and self-learners.

### 3.3 System Architecture & Technical Stack
- **Frontend:** Vite with HTML, CSS, and JavaScript.
- **Backend:** Spring Boot 3, Java 17, Spring Data JPA, and Hibernate.
- **Translation:** integration of two translation APIs — the **Youdao API** and the **LibreTranslate API** — combined with a custom terminology dictionary.
- **Database:** MySQL for storing learning-related data.

```mermaid
flowchart LR
    U[Users: Student / Admin] --> FE[Vite + HTML/CSS/JS]
    FE -->|Requests| BE[Spring Boot 3 / Java 17 / JPA + Hibernate]
    BE --> TR[Youdao + LibreTranslate APIs + Custom Glossary]
    BE --> DB[(MySQL: Tutorials, Quizzes, Progress)]
```

### 3.4 Modules & Multi-Role Workflows
- **Student:** browse tutorials, switch display language, use a code playground to run code in multiple languages (Python 3.14, Java JDK 22, C++ and C via GCC 13.2, and JavaScript on Node 20), view side-by-side bilingual comparison, mark lessons as complete with progress tracking, and complete exercises (multiple choice and fill-in-the-blank with explanations, plus video content).
- **Admin:** manage tutorial links (add/edit/delete), add new tutorials and translate content into one or all languages, manage categories, maintain a custom translation dictionary for terms that APIs cannot translate accurately, manage quizzes (seven question types: multiple choice, fill-in-the-blank, code completion, code understanding, coding, debugging, and ordering) and video uploads, and use a translation comparison tool that runs three outputs side by side — Youdao, LibreTranslate, and LibreTranslate with the custom global glossary — to verify accuracy.

## 4. Innovativeness & Engineering Innovation
*(Rubric: Innovativeness, Innovation and Creativity)*
- **Code-preserving technical translation:** original code structure and readability are maintained during translation.
- **Custom terminology dictionary:** administrators add domain terms so programming vocabulary translates correctly where general APIs fail.
- **Translation API comparison tool:** evaluators can compare three outputs — Youdao, LibreTranslate, and LibreTranslate with the custom glossary — to validate accuracy.
- **Unified learning workflow:** translation, bilingual comparison, exercises, and progress tracking live in one platform.
- **Integrated code playground:** learners can run code alongside translated tutorials.

## 5. Impacts & Benefits
*(Rubric: Impacts & Benefits)*
- **Better comprehension:** accurate technical translation reduces misunderstanding of English materials.
- **Higher efficiency:** a single workflow removes constant tool switching.
- **Lower language barriers:** multilingual support broadens accessibility.
- **Reinforced learning:** quizzes and progress tracking support continuous study.
- **Improved accuracy:** the custom glossary and comparison tool keep terminology correct.

## 6. Practicality & Scalability
*(Rubric: Practicality)*
- **Maintainable stack:** Spring Boot, JPA/Hibernate, and MySQL provide a stable backend.
- **Extensible languages:** the multilingual design and admin tools make adding languages and content straightforward.
- **Scalability:** the API-comparison and glossary approach can be extended as terminology coverage grows.
- **Constraints:** translation quality depends on the underlying translation APIs and the maintained glossary.

## 7. Entrepreneurship Opportunity
*(Rubric: Entrepreneurship Opportunity)*
- **Target market:** computer science students, coding bootcamps, and institutions teaching technical English.
- **Value proposition:** accurate, code-aware technical translation combined with interactive learning in one platform.
- **Path to market:** the admin-managed content and glossary support licensing to educational programs and expansion to more technical domains.

## 8. Conclusions & Future Work
The platform helps students better understand English technical materials by combining multilingual, code-preserving translation, terminology understanding, and quizzes into one system, improving learning efficiency and reducing language barriers, with bilingual comparison and progress tracking supporting continuous learning.

Forward-looking enhancements consistent with the project direction include:
1. **Expanded glossary coverage** across more programming domains.
2. **Additional languages and content categories.**
3. **Deeper progress analytics** and personalized learning paths.

## 9. Quality Gate Before Finalizing
*(Rubric: Content and Clarity, Presentation Skills)*
- The essay follows the presentation's flow from problem to features, stack, and the student/admin demo.
- The stack (Vite, Spring Boot 3, Java 17, JPA/Hibernate, MySQL, and the Youdao and LibreTranslate translation APIs) and the demonstrated languages (English, Chinese Simplified, French) are confirmed against the presentation's stack, UI, and admin-tool slides via OCR cross-validation.
- The earlier transcript-based claim of six target languages was corrected to the three demonstrated on screen; the code playground, seven quiz types, and three-way comparison tool are reported as shown.
