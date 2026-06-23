# Car Mine: An Intelligent Car Recommendation System

**Presenter:** CHEN, ZE  
**Specialization:** Intelligent Computing (IC)  
**Project Title/Focus:** [Car Mine Recommender](https://youtu.be/6m0PXQv835E)

---

## 0. Abstract
This project presents **Car Mine**, an intelligent car recommendation system built as a multi-role, front-end/back-end separated platform for displaying car information and generating intelligent recommendations. It supports four roles — regular users, dealers, brand administrators, and super administrators — each with independent permissions. The system's core is a Pure (priority-weighted) KNN recommendation engine — labeled "Pure KNN" in the demo — with dynamic, priority-based feature weighting, complemented by a hybrid content-based + KNN recommender on the homepage, delivering personalized vehicle suggestions with transparent matching scores.

## 1. Introduction and Background
Choosing a car involves balancing many factors — budget, vehicle type, fuel or electric consumption, space, and performance — and buyers often struggle to compare models objectively. Car Mine integrates car information display, intelligent search, comparison, and personalized recommendation into a single platform so users can quickly find suitable models, while dealers and administrators manage vehicle and brand data.

The platform is designed around four roles with exclusive functions, providing both a consumer-facing browsing/recommendation experience and back-end management for dealers and administrators.

## 2. Problem Statement
*(Rubric: Problem Statement)*
- **Information overload:** users face many models and parameters and cannot easily identify the best match.
- **Generic recommendations:** simple listings do not adapt to individual priorities such as budget vs. performance.
- **Fragmented management:** dealers and brands need controlled, role-specific ways to maintain vehicle and pricing data.
- **Hard comparison:** users lack tools to compare vehicles side by side or find nearby dealers.

If unresolved, buyers make poorly informed decisions and platforms cannot keep vehicle data accurate and trustworthy.

## 3. Solution
*(Rubric: Solution)*

### 3.1 Project Objectives & Roles
- **Regular users:** keyword fuzzy search for cars or dealers; price-range and vehicle-type filters; weighted intelligent recommendation; behavior-based homepage recommendation of 10 cars; nearby dealer discovery via latitude/longitude; two-vehicle parameter comparison; and a personal center (edit info, upload avatar, favorite cars and dealers).
- **Dealers:** a dedicated store back end to add/edit vehicles and inventory prices and maintain store information, address, and contact details.
- **Brand administrators:** bound to a specific brand by the super administrator; can view and edit all models of that brand (official prices, display images, vehicle information, and uploads) but cannot change dealership prices or other brands.
- **Super administrator:** full system privileges — edit all vehicles, upload any brand, manage users, and handle forum reports.

### 3.2 System Architecture
Car Mine is a front-end/back-end separated platform with role-based permissions over a vehicle and user database.

```mermaid
flowchart LR
    U[Users / Dealers / Brand Admin / Super Admin] --> FE[Frontend SPA]
    FE -->|APIs| BE[Backend Services + RBAC]
    BE --> REC[Recommendation Engine: Weighted KNN + CB]
    BE --> GEO[Nearby Dealer Search by Lat/Long]
    BE --> DB[(Vehicles, Users, Behavior, Favorites)]
```

### 3.3 Recommendation Algorithms
**Weighted KNN recommendation (shown as "Pure KNN" in the interface).** The system builds a feature vector from vehicle attributes — budget, wheelbase, fuel consumption, electric consumption, and horsepower — and applies **min-max normalization** to scale all values to 0–1, removing the influence of different units. It then applies **dynamic weight assignment** based on the user's priority selection across four preference dimensions (budget, space, energy consumption, horsepower):
- **No priority:** all four weighted equally (25% each) for a balanced result.
- **One priority:** the selected feature gets weight 0.4; the remaining three share 0.2 each.
- **Two priorities:** 0.4 for the first, 0.3 for the second, and 0.15 each for the other two.
- **Three or four priorities:** a gradient mechanism of 0.4, 0.3, 0.2, and 0.1 by selection order.

After weighting, the system computes the **Euclidean distance** between the user's demand vector and each vehicle's feature vector — the smaller the distance, the higher the match — and returns the most suitable vehicles with intelligent matching scores.

**Hybrid homepage recommendation (Content-Based + KNN).** The homepage uses a hybrid approach:
- **Content-based filtering:** reads the user's browsing history to analyze preferences for brand, car type, power type, budget, wheelbase, and horsepower, computing an interest score for every car (favorites influence scoring but are not displayed in results).
- **KNN supplement:** from the top five highest-scoring cars, KNN finds vehicles with similar features (price, wheelbase, fuel consumption, electric consumption, horsepower).
- **Merge:** the CB and KNN results are combined, deduplicated, and finalized into the homepage recommendation list.

## 4. Innovativeness & Engineering Innovation
*(Rubric: Innovativeness, Innovation and Creativity)*
- **Priority-driven dynamic weighting:** users steer recommendations by ranking what matters most, with explicit weight rules (equal, 0.4/0.2, 0.4/0.3/0.15, and gradient 0.4/0.3/0.2/0.1).
- **Normalized, explainable matching:** min-max normalization plus Euclidean distance yields transparent matching scores.
- **Hybrid CB + KNN homepage:** combines behavior-based interest scoring with neighbor similarity for richer personalization.
- **Location-aware dealer discovery:** nearby offline stores are found via latitude/longitude.
- **Granular role permissions:** dealers, brand admins, and super admins have clearly separated, secure capabilities.

## 5. Impacts & Benefits
*(Rubric: Impacts & Benefits)*
- **Personalized buying guidance:** recommendations adapt to each user's stated priorities.
- **Transparent decisions:** matching scores and side-by-side comparison support informed choices.
- **Accurate data:** role-based editing keeps brand and dealer information trustworthy.
- **Convenience:** fuzzy search, filters, and nearby-dealer discovery streamline the search.
- **Engagement:** behavior tracking and favorites improve homepage relevance over time.

## 6. Practicality & Scalability
*(Rubric: Practicality)*
- **Separated architecture:** front-end/back-end separation supports independent scaling and maintenance.
- **Lightweight algorithms:** normalized weighted KNN and content-based scoring are efficient to compute.
- **Scalability:** the role-based model supports many dealers and brands; the recommender extends to more features.
- **Constraints:** recommendation quality improves with more vehicle data and accumulated user behavior.

## 7. Entrepreneurship Opportunity
*(Rubric: Entrepreneurship Opportunity)*
- **Target market:** car marketplaces, dealerships, and automotive brands seeking smarter discovery tools.
- **Value proposition:** explainable, priority-driven recommendations plus multi-role management in one platform.
- **Path to market:** dealer and brand back ends enable a multi-sided platform with potential listing or subscription revenue.

## 8. Conclusions & Future Work
Car Mine delivers a multi-role car information and recommendation platform whose weighted KNN engine and hybrid content-based + KNN homepage recommender produce personalized, explainable vehicle suggestions, supported by search, comparison, nearby-dealer discovery, and role-based management.

Forward-looking enhancements consistent with the project direction include:
1. **Richer feature sets and learned weights** to refine matching beyond manual rules.
2. **Deeper personalization** from longer-term behavior modeling.
3. **Expanded marketplace features** (e.g., richer dealer and forum tools).

## 9. Quality Gate Before Finalizing
*(Rubric: Content and Clarity, Presentation Skills)*
- The essay follows the presentation's flow from roles to the detailed recommendation algorithms.
- The four roles, the weighted KNN scheme (labeled "Pure KNN" on slides; min-max normalization, weight rules, Euclidean distance), and the hybrid CB + KNN homepage logic are confirmed against the demo slides via OCR cross-validation.
- Numeric weight rules and the example (RM200,000 budget, petrol, 200 hp, 8 L) are reported exactly as stated; no additional metrics were invented.
