# Smart Library: An Image-Recognition Book Lending System

**Presenter:** WANG, JIARUI  
**Specialization:** Intelligent Computing (IC)  
**Project Title/Focus:** [AI Book-Cover Lending](https://youtu.be/__0YRpx9H8k)

---

## 0. Abstract
**Smart Library** is an image-recognition book lending system powered by **MobileNetV2, PaddleOCR, Flask, and MySQL**. Its key idea is that **the book becomes its own identifier**: instead of relying on a fragile barcode or an expensive RFID tag, the system recognizes a book directly from its cover using AI. This makes lending resilient (no label to damage), cost-effective (no RFID tags), and free of retrofitting, working with a library's existing books and infrastructure. The system runs on nothing more than a standard webcam and an ordinary PC.

## 1. Introduction and Background
Since libraries began, one challenge has sat at their core: managing the lending and returning of books. As collections grow into the thousands and tens of thousands, tracking every book, who borrowed it, and when it is due becomes surprisingly difficult. Two main technologies emerged to solve this: the traditional **barcode** circulation system (a printed label scanned at the counter) and **RFID** (an electronic tag embedded in each book). For decades libraries have relied on these approaches — but each has limitations that grow over time.

## 2. Problem Statement
*(Rubric: Problem Statement)*
- **Barcodes are cheap but fragile:** slow during peak hours, requiring a clear line of sight, failing on faded or damaged labels, and handling only one book at a time.
- **RFID is fast but expensive:** every book needs an electronic tag, plus dedicated scanning gates and readers throughout the building — too costly for many smaller libraries.
- **No balance of efficiency and affordability:** libraries are forced to choose between a system that is cheap but slow or one that is fast but costly.

That gap is exactly where an innovative new approach is needed.

## 3. Solution
*(Rubric: Solution)*

### 3.1 Project Objectives
The project is built around six objectives:
1. Design a **high-accuracy AI recognition engine**.
2. **Automate borrowing and returning** with no manual entry.
3. Ensure **real-time data integrity** for every transaction.
4. **Cut average transaction time by 50% or more**.
5. Provide **intuitive user interfaces** with cataloging assistance.
6. Prove the system runs on **affordable commodity hardware**.

### 3.2 System Architecture & Technical Stack
Smart Library uses a clean **three-layer client-server architecture**:
- **Presentation layer:** a browser-based web interface (Jinja2, HTML5, CSS3, JavaScript). An auto-capture algorithm in the HTML5 canvas runs every quarter second — converting the frame to grayscale, applying a Sobel gradient, checking for stability, then auto-capturing after a short countdown so the user never presses a button.
- **Application layer:** a Python **Flask** server. The transaction controller, built on **SQLAlchemy**, runs every borrow or return inside a `SELECT FOR UPDATE` row lock so two readers can never take the same copy at once. Access is guarded by role-based authentication using Werkzeug scrypt hashing.
- **Data & intelligence layer:** a **MobileNetV2** CNN in TensorFlow/Keras plus the **MySQL** database storing books, users, and loan records.

```mermaid
flowchart LR
    CAM[USB Webcam via WebRTC] --> AC[Auto-Capture: Grayscale + Sobel + Stability]
    AC -->|A1 HTTP POST| FLASK[Flask Transaction Controller — SQLAlchemy Row Lock]
    FLASK -->|A2| REC[MobileNetV2 Recognition Engine]
    REC -->|A3| DB[(MySQL: Books, Users, Loans)]
    FLASK -->|A4 JSON| UI[Browser Confirmation < 4s]
    OCR[PaddleOCR: ISBN, Title, Author, Publisher] --> FLASK
```

### 3.3 Modules & Data Flows
The system has four main modules: **image acquisition** (captures the cover via a standard webcam), the **recognition engine** (identifies the book without labels), **transaction management** (automates borrowing and returning safely under concurrent access), and **catalog & communication** (search, recommendations, and announcements).

Three data flows tie it together:
- **Flow A (borrow/return):** webcam → auto-capture → HTTP POST → Flask controller → MobileNetV2 recognition → MySQL update → JSON confirmation, all in under four seconds.
- **Flow B (cataloging):** a new book's cover goes to **PaddleOCR**, which auto-extracts the ISBN, title, author, and publisher.
- **Flow C (offline retraining):** the pipeline reads reference images, applies 50× augmentation, a stratified 70/15/15 split, retrains, evaluates on a held-out test set, and redeploys the model — all from one admin button.

The recognition model is trained with **two-phase transfer learning**: feature extraction with a frozen ImageNet backbone, then fine-tuning the top 30 layers at a much smaller learning rate.

## 4. Innovativeness & Engineering Innovation
*(Rubric: Innovativeness, Innovation and Creativity)*
- **Label-free identification:** the book cover itself is the identifier, eliminating fragile barcodes and costly RFID tags.
- **Hands-free auto-capture:** grayscale + Sobel gradient + stability detection capture the cover automatically without a button press.
- **Safe concurrency:** `SELECT FOR UPDATE` row locks guarantee a single physical copy cannot be borrowed twice at once.
- **One-button retraining:** augmentation, stratified split, evaluation, and redeployment are automated for librarians.
- **Zero special hardware:** runs on a standard webcam and ordinary PC with no retrofitting and zero per-book cost.

## 5. Impacts & Benefits
*(Rubric: Impacts & Benefits)*
- **Faster transactions:** automated borrow/return targets a 50%+ reduction in transaction time.
- **Lower cost:** no tags, gates, or readers, reusing existing infrastructure.
- **Reliability:** no labels to fade or damage.
- **Social impact aligned with UN SDGs:** Goal 4 (quality education) by removing lending barriers, Goal 9 (industry innovation) by replacing fragile labeling with AI, and Goal 10 (reduced inequalities) by running on affordable everyday hardware to bridge the digital divide.

## 6. Practicality & Scalability
*(Rubric: Practicality)*
- **Commodity hardware:** a working end-to-end borrow/return cycle on a standard webcam and PC.
- **Maintainable design:** the clean three-layer separation keeps the system organized, scalable, and easy to maintain.
- **Scalability path:** the presenter plans an approximate nearest-neighbor index to handle tens of thousands of titles efficiently.
- **Constraints:** recognition depends on retraining when new books are added, captured as fresh training data during cataloging.

## 7. Entrepreneurship Opportunity
*(Rubric: Entrepreneurship Opportunity)*
A three-tier commercialization model is proposed:
- **Community Edition:** free and self-hosted on the library's own computer, with essential features and no upfront cost.
- **Pro Edition:** a subscription adding cloud hosting, automatic nightly retraining, and analytics dashboards.
- **Enterprise Edition:** custom deployment for large multi-branch libraries with priority support and tailored integrations.

## 8. Conclusions & Future Work
Smart Library shows how image recognition can make book lending faster, smarter, and more accessible by turning the book cover into its own identifier on affordable hardware. It combines MobileNetV2 recognition, PaddleOCR cataloging, a Flask/SQLAlchemy transaction core with safe concurrency, and a MySQL data store.

Three future directions were presented:
1. **Scaling** via an approximate nearest-neighbor index for tens of thousands of titles.
2. **Mobile** with a native app for 24/7 self-service.
3. **Batch detection** with multi-object detection to check out several books at once.

## 9. Quality Gate Before Finalizing
*(Rubric: Content and Clarity, Presentation Skills)*
- The essay follows the presentation's flow from the barcode/RFID trade-off to the AI solution, architecture, data flows, demo, impact, and commercialization.
- The stack (MobileNetV2, PaddleOCR, Flask, SQLAlchemy, MySQL, TensorFlow/Keras) and specifics (auto-capture pipeline, `SELECT FOR UPDATE` locks, two-phase transfer learning, 50× augmentation, 70/15/15 split, sub-4-second response) are taken directly from the presenter's statements.
- Figures and goals are reported as stated; no metrics or technologies were invented.
