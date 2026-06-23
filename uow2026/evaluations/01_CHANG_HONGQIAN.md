# Deep Evaluation — CHANG, HONGQIAN (MRP Inventory System)

## 1. Problem Evaluation
The problem is practical and credible: stock mismatch, weak traceability, fragmented request handling, and limited managerial visibility are all typical pain points in engineering material management. The affordability angle for SMEs strengthens the case because it narrows the target segment and explains why existing commercial systems are not an automatic answer.

**Strengths**
- Practical operational pain points are clearly described.
- Problem scope is specific to engineering material workflows rather than “inventory in general.”
- The SME affordability argument gives the project a believable market anchor.

**Weaknesses**
- The statement is operationally strong but not benchmarked against current low-cost inventory SaaS offerings.
- Some bullets read more like required system functions than validated gaps.

**Verdict**: Strong real-world problem, slightly under-supported by competitor benchmarking.

## 2. Solution Evaluation
The solution fits the usage model reasonably well. A web-based, role-based client-server system is appropriate for warehouse, project, and approval workflows because these are process-heavy, multi-user operations rather than sensor-heavy mobile-first experiences.

**What fits well**
- React + Node/Express + MySQL is appropriate for a transactional business app.
- Role-specific workflows (admin, manager, approver, warehouse staff, project staff) mirror a real approval chain.
- Excel import/export is practical because SMEs often already operate with spreadsheets.
- Movement history and user session tracking are aligned with accountability needs.

**What is weaker**
- The project calls itself “MRP,” but what is described is closer to role-based inventory and request tracking than a fuller material requirements planning engine.
- There is no scanning, mobile workflow, or purchasing integration, which are important for warehouse practicality at scale.
- The architecture is sound, but not especially differentiated.

**Verdict**: Good operational fit and usable architecture, but closer to a strong inventory workflow system than a true MRP platform.

## 3. Innovation Evaluation
Innovation is moderate. The strongest contribution is workflow shaping rather than new AI, algorithmic, or systems research.

**Positive points**
- Differentiated request routing by request type is thoughtful.
- Direct stock updates on approval improve process integrity.
- Automatic audit trails and role-aware interfaces are valuable in practice.

**Limits**
- Most features are standard enterprise inventory patterns.
- There is little technical novelty beyond assembling known modules into a coherent system.

**Verdict**: Useful practical engineering, but mostly incremental rather than innovative.

## 4. Entrepreneurship Opportunity
Commercially, this has a believable SME niche. The strongest selling point is “lighter and cheaper than enterprise systems, but more structured than spreadsheets.”

**Why someone might pay**
- Clear ROI from improved traceability and reduced stock confusion.
- SMEs and labs often need exactly this level of complexity.
- Web-based delivery reduces deployment friction.

**Why growth could be hard**
- The market is crowded with low-cost inventory tools.
- It needs sharper differentiation (industry templates, mobile scanning, procurement integration) to win.

**Would I pay for it?**
- **Maybe, if I were an SME engineering team currently living in Excel.**

## Final Verdict
A solid, credible SME operations project with good workflow alignment and realistic value, but limited technical differentiation.
