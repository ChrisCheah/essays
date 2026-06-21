# Checklist & Instructions for Automated Essay Scoring

This guide preserves the exact process and criteria used to assess student final-year project pitches and essays. Use these procedures to maintain consistency, reliability, and objective scoring transparency in future sessions.

---

## 1. Directory Structure Setup
When running a new scoring cycle, ensure files are organized as follows:
```
/workspace/
  ├── ScoringCriteria.MD        # The evaluation matrix (rubric)
  ├── CopilotScore.MD           # The target scoreboard table
  └── [Student_ID]_[NAME].md    # Individual student essay files
```

---

## 2. Reading the Rubric (`ScoringCriteria.MD`)
Assess essays across the following **9 distinct categories**. Each category uses a 10-point scale partitioned into performance bands:

| Performance Band | Score Range | Evaluation Guidance |
| :--- | :---: | :--- |
| **Excellent** | **9–10** | *Meet all (10) or most (9)* criteria with substantial, well-researched, or highly professional supporting evidence. |
| **Good** | **7–8** | Adequately defined. Identifies relevant details, but may require minor refinements, depth, or further validation. |
| **Fair** | **4–6** | Partially complete. Demonstrates moderate skill, but has noticeable gaps, lacks design depth, or lacks originality. |
| **Poor / Minimal** | **1–3** | Poorly defined, incomplete, or not relevant. Lacks clear structure or core capabilities. |

### The 9 Categories
1. **Problem Statement:** Clear definition, thorough research, and cs relevance.
2. **Solution:** Technical soundness, system design completeness, implementation details.
3. **Innovativeness:** Originality of approach, methodology, or features.
4. **Impacts & Benefits:** Potential for real-world impact or societal contribution (SDG alignment).
5. **Practicality:** Feasibility, scalability, and performance considerations (e.g., caching, DB locks).
6. **Content and Clarity:** Structural layout, flow, readable schematics/charts.
7. **Presentation Skills:** Clarity of delivery, tone, and organization (deduced from transcripts or writing posture).
8. **Innovation and Creativity:** Demonstrated thinking out of standard configurations.
9. **Entrepreneurship Opportunity:** Pre-commercial readiness, MVP commercialization viability.

---

## 3. Step-by-Step Scoring Workflow

### Step 1: Read the Essay
- Identify the project specialization (**Software Engineering (SE)** vs. **Intelligent Computing (IC)**). This dictates technical expectations (e.g., SE favors RBAC, system modularity, and database integrity; IC favors algorithmic designs, classifiers, and AI training).
- Document features like caching (Redis), security hashing (bcrypt), and concurrent locks.

### Step 2: Map to Rubric & Draft Marks
- Compare the essay sections against the performance descriptions.
- **Tip for 9 vs 10:** Award a `10` only if there is exceptional, production-grade detail with concrete metrics or real integration evidence. Award an `8` or `9` for strong academic performance. Award lower marks `4–6` if the student relies too heavily on generic system design templates without demonstrating specific implementation outcomes.

### Step 3: Compute the Cumulative Total
- Add the scores across all 9 categories to calculate the total out of 90:
  $$\text{Total Score} = \sum_{i=1}^{9} \text{Category}_i$$

### Step 4: Write the Scoring Row
Insert the scores and a consolidated assessment in the markdown table inside `CopilotScore.MD` using the following exact layout:

```markdown
| [ID] | [STUDENT NAME] | [C1] | [C2] | [C3] | [C4] | [C5] | [C6] | [C7] | [C8] | [C9] | [Total] | [Remark] |
```

### Step 5: Format the `Remark` Column
Include the precise reasoning for each category in a single compressed line inside the `Remark` cell using this exact prefix pattern:
> `Problem Statement [Score]: [Reason]. Solution [Score]: [Reason]. ... Entrepreneurship Opportunity [Score]: [Reason].`

---

## 4. Best Practices for Automated Evaluators

- **Validate Table Rigor:** Run regular syntax checks to ensure and confirm that markdown pipes (`|`) match the exact table headers across all rows.
- **Enforce Contrast:** If an essay utilizes highly repetitive generic boilerplate templates (e.g., standard tiered architecture diagrams without custom logic changes), reflect this with moderate scores in *Innovativeness* (6–7) and *Innovation and Creativity* (6–7).
- **Verify Sum Consistency:** Double-check that the `Total` column strictly equals the sum of the individual scores to avoid calculation errors.
