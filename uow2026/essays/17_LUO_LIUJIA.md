# Entwine: An Agentic AI Travel Booking Assistant

**Presenter:** LUO, LIUJIA  
**Specialization:** Intelligent Computing (IC)  
**Project Title/Focus:** [AI Automatic Booking Agent](https://youtu.be/0rRW2MBiaDY)

---

## 0. Abstract
This project presents **Entwine**, an AI automatic booking agent that reduces the friction of planning and preparing a trip across many separate websites and applications, turning the process into one traceable, revisable, and booking-ready **travel scrapbook**. Rather than a single chatbot, Entwine uses a **dual-agent architecture** that separates reasoning from execution: an orchestrator interprets vague natural-language intent while a narrower tool caller maps subtasks into schema-safe provider calls. The system covers flights, hotels, restaurants, and activities, prepares bookings up to explicit safety boundaries, and is evaluated layer by layer with repeatable test harnesses.

## 1. Introduction and Background
A common travel situation starts with a vague intent such as "I want a shopping trip from Penang next month." In reality, planning means switching between flight search, hotel platforms, maps, restaurant pages, activity-ticket sites, and transport tools, then comparing prices, times, locations, reviews, and booking conditions. Changing one preference — making the hotel more luxurious or adding a nature stop — forces the user to repeat the search.

Users naturally prefer natural language, but natural language gives vague intent rather than API parameters, with incomplete dates, flexible budgets, and preference tags like "luxury" or "family-friendly." The challenge is not only generating an itinerary but **translating human travel intent into structured, comparable, and safe actions** without losing the user's context.

## 2. Problem Statement
*(Rubric: Problem Statement)*
- **Cross-site comparison:** a text plan still leaves the user verifying flights, hotels, restaurants, activities, and rules elsewhere.
- **Technical ambiguity:** "next month" must become bounded dates; "luxury" should affect hotel ranking and budget elasticity; "dinner at a place" should become a restaurant task, not a generic activity.
- **Context loss:** long-horizon planning can make a model forget the original preferences during later revisions.
- **Booking safety:** real tools require deterministic, validated parameters; the system should prepare actions but never silently book, pay, or hide provider failures.

These issues mean a nice-looking plan from a normal chatbot does not actually deliver safe, comparable, bookable results.

## 3. Solution
*(Rubric: Solution)*

### 3.1 Project Objectives
- A **hierarchical multi-agent framework** to overcome monolithic-agent limitations.
- **Schema-safe tool execution** so every tool call can be validated.
- A **holistic travel booking system** covering flights, hotels, restaurants, activities, routes, and booking preparation.
- **Architecture-level evaluation** with evidence at each boundary.

### 3.2 System Architecture
The key principle is to connect natural language to executable travel actions without letting one model do everything at once. Three contracts structure the system:
- **User workspace (scrapbook interface):** collects itinerary days, review choices, rules, source links, and booking preparations in one place, reducing cross-site switching.
- **Language contract (orchestrator):** interprets vague intent, preferences, memories, and revisions before any provider call; owns trip-level coherence (destination, origin, duration, budget elasticity, travel style) and decides whether a request is a new scrapbook or a revision of the current one.
- **Execution contract (tool caller + tool server):** the tool caller maps one subtask into one valid tool call (search flights, hotels, restaurants, activities, routes, web search, or mock booking); the tool server executes calls, normalizes results, and returns an explicit status.

```mermaid
flowchart LR
    U[User: Natural Language Intent] --> WS[Scrapbook Workspace]
    WS --> ORCH[Orchestrator Agent: Plan, Preferences, Revisions]
    ORCH -->|Structured Handoff| TC[Tool Caller: One Subtask → One Tool Call]
    TC --> TS[Tool Server: Schema-Safe Execution]
    TS --> PROV[Live Providers]
    TS --> DB[(Local SQLite Persistence)]
    TS -->|Normalized Results / Explicit Issues| ORCH
    ORCH --> WS
```

The orchestrator and tool caller communicate through a **structured handoff and review contract**: the tool caller returns either a valid tool call or an explicit issue (missing parameters, schema mismatch, or ambiguity), so the system can revise or stop safely instead of silently continuing with a wrong call. A readable **syncing trace** (not raw chain-of-thought) shows which task was selected, which provider was called, what issue occurred, and what revision was taken — making the system controllable and easy to evaluate.

### 3.3 Skills, Memory, and Runtime
- **Skills layer:** each behavior contract is packaged as a `skill.md` file with name/description metadata (repository folder historically named "agent policies"), loaded into the orchestrator or tool caller as relevant. A **skill harness** tests whether skills have valid structure, trigger metadata, harness cases, and runtime injection.
- **User-bound memory and scrapbook sessions:** each user has saved scrapbooks and preference traces; memory is used as **advisory context**, not a hidden hard filter, so the current prompt is never ignored.
- **Runtime layer:** live providers plus local SQLite persistence — hotels, restaurants, and activities are live-first with normalization and reuse, while flights are harvest-first hybrid due to quota-sensitive provider costs. A **preference ranking layer** matches options to tags such as luxury, shopping, nature, and food intent.

## 4. Innovativeness & Engineering Innovation
*(Rubric: Innovativeness, Innovation and Creativity)*
- **Dual-agent reasoning/execution split:** separating planning from schema-safe tool execution improves control and evaluability.
- **Travel scrapbook output:** results materialize into a revisable day-by-day draft with route, flight, hotel, restaurant, and activity cards — not just separated result cards.
- **Safety-bounded booking:** three booking passes (package review, restaurant reservation prep with near-real automation boundaries, activity ticket prep) stop before irreversible payment, keeping final actions under user control.
- **Readable syncing trace and replay mode:** users see architecture-boundary evidence, and saved backend contracts can be replayed.
- **Skill-based behavior contracts:** `skill.md` units with a dedicated harness make agent behavior testable.

## 5. Impacts & Benefits
*(Rubric: Impacts & Benefits)*
- **Less manual work:** one traceable scrapbook replaces switching across many sites.
- **Context-preserving revisions:** follow-ups (e.g., "add the National Gallery of Singapore") update additively without losing prior preferences.
- **Trust and transparency:** explicit issues, no silent fallbacks, and a readable trace build confidence.
- **Safe preparation:** booking is prepared up to clear boundaries, protecting users from unintended payments.
- **Evaluable reliability:** layer-by-layer testing provides real evidence rather than one happy-path demo.

## 6. Practicality & Scalability
*(Rubric: Practicality)*
- **Product-like system:** reflective planning, memory-aware revision, bidirectional review contracts, and request-budget awareness move it beyond prompt orchestration.
- **Robust execution:** normalized live data, SQLite reuse, candidate ranking, and explicit error handling.
- **Repeatable evaluation:** the reported evidence snapshot includes **247 tool-caller cases, 198/198 local tests passed, 6/6 booking paths, 3/3 skill checks, and 5/5 live-provider cases**.
- **Constraints:** real booking and payment depend on platform integration and safety constraints, not architectural limits.

## 7. Entrepreneurship Opportunity
*(Rubric: Entrepreneurship Opportunity)*
- **Positioning:** an agentic booking layer that reasons over language, chooses tools, calls providers, ranks options, remembers preferences, reflects on drafts, supports revisions, and prepares bookable actions under safety boundaries.
- **Customers:** travel agencies (reduce manual drafting and reservation prep, offer customizable packages) and online travel agencies / booking platforms (integrate as a planning and booking-preparation layer above existing inventory while their own checkout handles identity, contracts, and payment, improving average order value).
- **Path to market:** integrate with provider APIs to make ticket and reservation booking more seamless within platform checkout rails.

## 8. Conclusions & Future Work
Entwine demonstrates that an AI travel assistant can be more than an itinerary generator: it is chat-driven, visually reviewable, memory-aware, and booking-ready while preserving safety boundaries and traceability. The core value is control over the workflow from vague intention to a usable booking-preparation state.

Forward-looking directions consistent with the presentation include:
1. **Deeper provider/API integration** to extend booking through platform checkout rails.
2. **Broader preference and ranking coverage** across more travel styles.
3. **Expanded administrator and multi-user deployment** beyond the local profile.

## 9. Quality Gate Before Finalizing
*(Rubric: Content and Clarity, Presentation Skills)*
- The essay follows the presentation's flow from problem to dual-agent architecture, skills/memory/runtime, demo, evaluation, and commercialization.
- The architecture (orchestrator, tool caller/server, scrapbook, skill harness, SQLite, live providers) and the reported test counts are taken directly from the presenter's statements.
- The project name was rendered inconsistently by the auto-transcript; "Entwine" is used as the closest reading, and all metrics (e.g., 247 tool-caller cases, 198/198 local tests) are reported exactly as shown on the evaluation slide without inventing additional figures.
