# Checklist & Instructions for Automated Essay Scoring

This guide preserves the exact process and criteria used to assess student final-year project pitches and essays. Use these procedures to maintain consistency, reliability, and objective scoring transparency in future sessions.

---

## 1. Directory Structure Setup
When running a new scoring cycle, ensure files are organized as follows:
```
/uow2026
  ├── SCORING_INSTRUCTIONS.MD        # The evaluation matrix (rubric)
  ├── CopilotScore.MD           # The target scoreboard table
  └── [Student_ID]_[NAME].md    # Individual student essay files
```

---

## 2. Reading the Rubric (`Rubrics.MD`)
Assess essays across the following **9 distinct categories**. Each category uses a 10-point scale partitioned into performance bands:

| Performance Band | Score Range | Evaluation Guidance |
| :--- | :---: | :--- |
| **Excellent** | **9–10** | *Meet all (10) or most (9)* criteria with substantial, well-researched, or highly professional supporting evidence. |
| **Good** | **7–8** | Adequately defined. Identifies relevant details, but may require minor refinements, depth, or further validation. |
| **Fair** | **4–6** | Partially complete. Demonstrates moderate skill, but has noticeable gaps, lacks design depth, or lacks originality. |
| **Poor / Minimal** | **1–3** | Poorly defined, incomplete, or not relevant. Lacks clear structure or core capabilities. |

### The 9 Categories (Weighted Scale)
1. **Problem Statement (10%):** Clear definition, thorough research, and cs relevance.
2. **Solution (35%):** Technical soundness, system design completeness, implementation details.
3. **Innovativeness (10%):** Originality of approach, methodology, or features.
4. **Impacts & Benefits (10%):** Potential for real-world impact or societal contribution (SDG alignment).
5. **Practicality (5%):** Feasibility, scalability, and performance considerations (e.g., caching, DB locks).
6. **Content and Clarity (10%):** Structural layout, flow, readable schematics/charts.
7. **Presentation Skills (5%):** Clarity of delivery, tone, and organization (deduced from transcripts or writing posture).
8. **Innovation and Creativity (5%):** Demonstrated thinking out of standard configurations.
9. **Entrepreneurship Opportunity (10%):** Pre-commercial readiness, MVP commercialization viability.

---

## 3. Step-by-Step Scoring Workflow

### Step 1: Read the Essay
- Identify the project specialization (**Software Engineering (SE)** vs. **Intelligent Computing (IC)**). This dictates technical expectations (e.g., SE favors RBAC, system modularity, and database integrity; IC favors algorithmic designs, classifiers, and AI training).
- Document features like caching (Redis), security hashing (bcrypt), and concurrent locks.

### Step 2: Map to Rubric & Draft Marks
- Compare the essay sections against the performance descriptions.

### Step 3: Compute the Cumulative Total
- Apply the weightage to each category score (which is on a 0–10 scale) to calculate the final total out of 100:
  $$\text{Total Score} = \sum_{i=1}^{9} \left( \frac{\text{Category Score}_i}{10} \times \text{Weightage}_i \right)$$

### Step 4: Write the Scoring Row
Insert the scores and a consolidated assessment in the markdown table inside `CopilotScore.MD` using the following exact layout:

```markdown
| [ID] | [STUDENT NAME] | [C1] | [C2] | [C3] | [C4] | [C5] | [C6] | [C7] | [C8] | [C9] | [Total] |
```
For Column C1..C9, Include the precise reasoning for each category using this exact prefix pattern:
> `[Score]: \n[Reason]`

---

## 4. Updating the Industry Panel Excel File
After finalizing the scores in `FinalScore.MD` or `CopilotScore.MD`, synchronize the data with the official evaluation spreadsheet:

- **Target File:** `uow2026\Judging Rubrics for Industry Panel.xlsx`
- **Scoring Scale Conversion:** The Markdown file uses a **0–10 scale** for readability, while the Excel file requires a **0–100 scale** for each category. **Multiply all individual category scores by 10** when entering them into Excel.
- **Weighted Total:** The `Total` column (Column N in Excel) should match the calculated weighted total from the Markdown file.
- **Automation Preference:** Use the provided Python automation scripts (e.g., using `openpyxl`) to perform the update. This ensures name mapping and scale conversions are error-free. 
    > *Note: Ensure the Excel file is closed before running update scripts to avoid permission errors.*

---

## 5. Best Practices for Automated Evaluators

- **Validate Table Rigor:** Run regular syntax checks to ensure and confirm that markdown pipes (`|`) match the exact table headers across all rows.
- **Enforce Contrast:** If an essay utilizes highly repetitive generic boilerplate templates (e.g., standard tiered architecture diagrams without custom logic changes), reflect this with moderate scores in *Innovativeness* (6–7) and *Innovation and Creativity* (6–7).
- **Verify Sum Consistency:** Double-check that the `Total` column reflects the weighted sum of the individual category scores to avoid calculation errors.
