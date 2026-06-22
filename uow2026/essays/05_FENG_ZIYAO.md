# NewFlex: A Scalable Movie Recommendation System Built with Deep Learning

**Presenter:** FENG, ZIYAO  
**Specialization:** Software Engineering (SE)  
**Project Title/Focus:** [NewFlex Recommender](https://youtu.be/sgK9ZG3rAto)

---

## 0. Abstract
This project presents **NewFlex**, a scalable movie recommendation system built with deep learning. It implements and compares three neural recommendation models — Matrix Factorization (MF), Generalized Matrix Factorization (GMF), and Neural Matrix Factorization (NeuMF) — within a complete, deployable full-stack application. NewFlex separates an offline training pipeline from online recommendation serving and adds a cold-start fallback strategy, addressing the accuracy, scalability, and data-scarcity challenges that affect real recommendation systems. The system is evaluated with multiple metrics and demonstrated through a working web application.

## 1. Introduction and Background
Streaming platforms offer thousands of movies and TV shows, and with so much content available, users struggle to find something they actually want to watch. As a result, many good movies are overlooked. Recommendation systems help users discover content that matches their interests.

The presenter identifies three main challenges in building a recommendation system: **accuracy** (traditional models may not fully capture user preferences), **scalability** (generating recommendations for every user can be computationally expensive), and **data scarcity** (most users rate only a small number of movies, providing limited information). NewFlex is designed to address these challenges through neural recommendation models, an offline training pipeline, and a cold-start fallback strategy.

## 2. Problem Statement
*(Rubric: Problem Statement)*
- **Accuracy limits:** traditional models may not fully capture nuanced user preferences.
- **Scalability cost:** generating recommendations for every user can be computationally expensive.
- **Data scarcity / cold start:** most users rate only a few movies, and brand-new users have no history at all.
- **Practical deployment:** research models often lack the reliability, testing, and serving design needed for a real application.

If unresolved, users receive poor recommendations, systems fail to scale, and good models never reach production.

## 3. Solution
*(Rubric: Solution)*

### 3.1 Project Objectives
- Build a **recommendation pipeline** training three models: MF, GMF, and NeuMF.
- **Evaluate** the models using multiple performance metrics.
- Develop a **fully functional, deployable recommendation system**.

### 3.2 System Architecture & Technical Stack
NewFlex follows a three-tier architecture with a key separation between offline training and online serving so recommendations are generated quickly:
- **Frontend:** React (user interaction).
- **Backend:** Flask (authentication, movie search, ratings, and recommendations).
- **Data layer:** SQLite for application data, with trained PyTorch models loaded when the system starts.

```mermaid
flowchart LR
    U[User] --> FE[React Frontend]
    FE -->|Requests| BE[Flask Backend: Auth, Search, Ratings, Recommend]
    BE --> MODELS[Trained PyTorch Models: MF / GMF / NeuMF]
    BE --> DB[(SQLite: Users, Movies, Ratings)]
    TRAIN[Offline Training Pipeline] --> MODELS
```

When a user opens the recommendation page, the React frontend requests recommendations from Flask, which retrieves the user's history, generates scores, removes already-rated movies, ranks the rest, and returns the top results — keeping the frontend light and all recommendation logic on the server.

### 3.3 Models, Data, and Modules
- **Dataset:** the MovieLens 10M dataset, which after preprocessing contains roughly 70,000 users, 10,000 movies, and nearly 10 million ratings. Each user's ratings are split chronologically into training, validation, and testing sets to prevent future information from leaking into training.
- **MF:** the baseline, representing users and movies as embeddings and predicting ratings via dot product.
- **GMF:** extends MF to learn more flexible user–movie interactions.
- **NeuMF:** combines a GMF branch (simple interactions) with a multi-layer perceptron (MLP) branch (complex, non-linear patterns); the outputs are combined for the final prediction. All three models use the same embedding size and training settings for a fair comparison.
- **Application features:** homepage with personalized, popular, and top-rated movies; movie details with ratings and a watch list; instant search; a personalized "For You" page; and a model-comparison feature where users can see how MF, GMF, and NeuMF rank recommendations differently.

## 4. Innovativeness & Engineering Innovation
*(Rubric: Innovativeness, Innovation and Creativity)*
- **Multi-model comparison in-app:** users and evaluators can directly compare recommendations produced by MF, GMF, and NeuMF, with rankings updating instantly as ratings change.
- **Cold-start fallback:** brand-new users (fewer than five rated movies) receive popularity-based suggestions, switching to personalized recommendations once enough history exists.
- **Offline/online separation:** decoupling model training from serving keeps response times low (well below 100 ms in testing).
- **Activity-aware model selection:** NeuMF was chosen for deployment because it performed increasingly well as more user data became available, strictly outperforming the others for users with many ratings.
- **Engineering rigor:** comprehensive backend, frontend, and end-to-end testing, repeated experiments with multiple random seeds, and full Docker containerization.

## 5. Impacts & Benefits
*(Rubric: Impacts & Benefits)*
- **Better discovery:** users find relevant content among thousands of titles.
- **Reliable evaluation:** multiple metrics (RMSE, coverage, HR@10, NDCG@10) reveal each model's strengths and trade-offs.
- **Responsiveness:** recommendation response times stay well below 100 ms.
- **Scalability evidence:** as training data grows, training time increases predictably while accuracy continues to improve.
- **Deployability:** containerization and thorough testing make the system reliable and practical to run.

## 6. Practicality & Scalability
*(Rubric: Practicality)*
- **Deployment readiness:** the application is fully containerized with Docker and tested across multiple scenarios.
- **Scalable design:** the offline/online split and predictable training behavior indicate the system can scale as the dataset grows.
- **Practical model choice:** NeuMF provides a strong foundation for future improvement as user histories deepen.
- **Constraints:** SQLite suits the prototype; a production-scale database and automated retraining would support larger deployments.

## 7. Entrepreneurship Opportunity
*(Rubric: Entrepreneurship Opportunity)*
- **Target market:** streaming and content platforms seeking improved discovery and engagement.
- **Value proposition:** a deployable, well-tested recommendation engine with transparent multi-model comparison.
- **Path to market:** the containerized full-stack design supports integration as a recommendation service, extended with production features for scale.

## 8. Conclusions & Future Work
NewFlex demonstrates how neural recommendation models can be applied in a real-world system, delivering a complete and deployable full-stack application with reliable evaluation and testing. The results provide insight into the strengths and trade-offs of MF, GMF, and NeuMF.

Forward-looking enhancements mentioned by the presenter include:
1. **Content-based features** (movie text and cast information) to address cold start for new movies.
2. **Implicit feedback** (clicks, watch history, viewing time) to better capture user preferences.
3. **Production-level features**: PostgreSQL, automated model retraining, performance monitoring, A/B testing, and explainable recommendations.

## 9. Quality Gate Before Finalizing
*(Rubric: Content and Clarity, Presentation Skills)*
- The essay follows the presentation's flow from challenges to models, architecture, evaluation, and demo.
- The stack (React, Flask, SQLite, PyTorch), the three models, the MovieLens 10M dataset, and the evaluation metrics are taken directly from the presenter's statements.
- Metrics and figures (e.g., response times below 100 ms, ~70k users) are reported only as stated in the video; no additional numbers were invented.
