# CodeAgent: An Autonomous AI Framework for Self-Verifying Software Debugging

**Presenter:** GOU, YUHAN  
**Specialization:** Intelligent Computing (IC)  
**Project Title/Focus:** [CodeAgent](https://youtu.be/pgwbGi1NpII)  

---

## 0. Abstract
CodeAgent is an autonomous, remote debugging framework that moves beyond passive code suggestion toward an agent that acts, executes, and verifies its own work before reporting back. Whereas conventional AI coding assistants generate text that a human must still run and validate, CodeAgent operates a closed reasoning–action loop inside a secured execution environment, repairs faulty code, and confirms the fix against tests. Built on a three-tier decoupled architecture, a ReAct (Reasoning + Acting) control loop, a cost-aware dual-model routing strategy, and a Docker-isolated execution sandbox, the system targets the large share of developer time consumed by debugging and maintenance. Its guiding message is to "stop debugging and start building," and it aligns with UN Sustainable Development Goals 8 (Decent Work and Economic Growth) and 9 (Industry, Innovation and Infrastructure).

## 1. Introduction and Background
Modern software teams spend a disproportionate amount of effort not on building new features but on fixing defects and maintaining existing (legacy) code — by the presenter's framing, up to roughly half of developer time. This maintenance burden is a structural bottleneck on innovation.

A first wave of AI coding assistants (such as GitHub Copilot) has improved productivity, but these tools remain **passive text generators**: they can propose a fix, yet they cannot run the code or verify whether the suggested fix actually works. The result is frequent AI "hallucinations" — plausible-looking but incorrect changes that a developer must still validate manually. CodeAgent is presented as a response to this gap, shifting from a *human-with-tool* model to a *human-supervising-agent* model in which the AI acts in a real environment, verifies its own output, and only reports success once the job is genuinely done.

## 2. Problem Statement
*(Rubric: Problem Statement)*
- **Maintenance dominates developer time:** a large share of engineering effort goes to debugging and maintaining legacy code rather than creating value, throttling innovation.
- **Existing AI assistants cannot execute or verify:** passive generators suggest fixes without running them, so correctness is unproven at the point of suggestion.
- **Hallucination risk:** unverified AI edits can introduce subtle, incorrect changes to business logic, eroding trust and adding rework.
- **Missing test coverage:** developers often submit code to debug without accompanying test cases, leaving any fix unvalidated and unsafe to apply.

If unresolved, these issues sustain high debugging overhead, slow release cycles, and unreliable automated fixes that teams cannot safely adopt.

## 3. Solution
*(Rubric: Solution)*

### 3.1 Project Objectives
- Deliver an **autonomous agent** that not only proposes but **executes and verifies** code fixes end-to-end.
- Enforce **safety-by-design** so AI-generated commands can never compromise or crash the host.
- **Reduce AI operating cost** through intelligent model routing rather than using one expensive model for every task.
- **Guarantee validation** by synthesizing tests when none are supplied, enforcing test-driven development.
- Provide both an **interactive web UI** and a **headless CLI** suitable for automated pipelines.

### 3.2 System Architecture & Technical Stack
CodeAgent uses a strict **three-tier, decoupled architecture** so that user-interface activity never interrupts the agent's core reasoning, and code execution is fully isolated from the application:

- **Presentation layer (dual interface):** an interactive **Streamlit** web UI for human developers, plus a **headless CLI** for automated/alternative pipelines.
- **Orchestration layer:** the CodeAgent runner operates independently of the UI, so frontend refreshes do not interrupt the AI's reasoning loop. Reasoning is governed by the **ReAct (Reasoning + Acting)** pattern.
- **Execution layer:** the physical execution of AI-generated commands, completely isolated from the main application inside a sandbox.

```mermaid
flowchart TB
    subgraph Presentation
        UI[Streamlit Web UI]
        CLI[Headless CLI]
    end
    subgraph Orchestration
        RUN[CodeAgent Runner]
        REACT[ReAct Reasoning + Acting Loop]
        ROUTE[Dual-Model Router]
    end
    subgraph Execution
        SBX[Ephemeral Docker Sandbox<br/>bind-mounts, 1 CPU / 512MB RAM, 30s timeout]
    end
    UI --> RUN
    CLI --> RUN
    RUN --> REACT --> ROUTE
    ROUTE --> SBX
    SBX -->|test results / logs| REACT
    REACT -->|verified fix + report| UI
```

**Dual-model routing strategy.** Rather than using a single expensive LLM for everything, CodeAgent routes tasks between two **DeepSeek** models:
- **DeepSeek-V4-Pro** — strict logical reasoning with **JSON-enforced tool execution**, used for complex debugging decisions; and
- **DeepSeek-V4-Flash** — a low-latency model that powers the conversational interface.

This decoupled routing optimizes token usage on the principle of "right model, right task, right cost," improving performance while substantially reducing API cost.

**Security stack.** Because the agent acts automatically, security is treated as the top priority. Every shell command generated by the AI is executed inside an **ephemeral Docker sandbox** via **bind-mounts** with **no host system access**. Hard resource limits cap each run at **1 CPU, 512 MB RAM, and a 30-second timeout**, preventing runaway processes. These guardrails ensure that even if the AI writes an infinite loop, it can never crash the host server.

### 3.3 System Modules & Multi-Role Workflows
- **Workspace import:** developers upload local `.py` files or clone a GitHub repository directly with no setup friction; two modes are offered — *Auto-Test* (source code only) and *Strict TDD* (developer supplies their own tests).
- **Pre-flight static analysis:** before any code runs, a static **AST analyzer** parses the uploaded script *without executing it*, identifies classes and functions, and computes **cyclomatic/branching complexity** to present **instant risk mapping** that flags high-risk paths before the agent touches them.
- **Autonomous repair loop:** the agent runs fully autonomously — reading errors, writing patches, and self-verifying through **PyTest** in a closed loop; failed patches automatically trigger re-analysis and revised strategies. A live **Mermaid state-machine** visualization updates at ~1 Hz without blocking the UI.
- **Zero-shot auto-test (TDD enforcement):** if a developer uploads a script with no test cases, CodeAgent **dynamically synthesizes PyTest scripts** to validate behavior *before* it is allowed to modify business logic, strictly enforcing test-driven development.
- **Outputs:** on success the system generates a clean **GNU-style unified diff** (what changed, why, and its impact); the repaired workspace can be downloaded as a **ZIP** alongside a **Markdown QA audit report** capturing full reasoning traces and code diffs.
- **"Colleague chat":** an integrated assistant explains the fixes and answers follow-up questions in **English, Bahasa Melayu, or Mandarin**.
- **Enterprise ROI dashboard:** real-time metrics for bugs resolved, time saved, and cost saved communicate business value.
- **Interactive web terminal:** a toggled "console" mode runs headless CLI commands, demonstrating that the core engine can operate in the background and be integrated into CI/CD pipelines (e.g., Jenkins or GitHub Actions).

## 4. Innovativeness & Engineering Innovation
*(Rubric: Innovativeness, Innovation and Creativity)*
- **Self-verifying agent, not a text generator:** CodeAgent executes and validates its own fixes in a real environment, directly addressing the hallucination weakness of passive assistants.
- **Cost-aware dual-model routing:** splitting reasoning and conversational workloads across **DeepSeek-V4-Pro** (reasoning/debugging) and **DeepSeek-V4-Flash** (conversation) reduces token cost without sacrificing reasoning quality.
- **Deterministic tool control over the LLM:** the reasoning agent's sampling **temperature is fixed at 0.2** for near-deterministic tool selection, and outputs are constrained to a strict ReAct schema validated by the Python backend — treating the model as a controllable policy network rather than a black box.
- **Context engineering for debugging:** PyTest stack traces are injected back into the model's context so the self-attention mechanism focuses precisely on error logs during the next reasoning step.
- **Zero-shot test synthesis:** automatically generating tests when none exist closes the validation gap and makes autonomous repair safe to apply.

## 5. Impacts & Benefits
*(Rubric: Impacts & Benefits)*
- **Direct time savings:** by the presenter's demonstration, a single debugging session can save on the order of **4.5 hours** of R&D time.
- **Cost reduction:** that translates to an estimated **~RM225** saving per session for software SMEs, with debugging overhead potentially reduced by **up to 30%**.
- **Enterprise transparency:** every session can be exported as a Markdown QA audit report, supporting accountability and review.
- **Developer focus:** automating repetitive, low-level debugging frees engineers for higher-value creative work, supporting **SDG 8** (decent work) and **SDG 9** (industry innovation).

## 6. Practicality & Scalability
*(Rubric: Practicality)*
- **Deployment readiness:** the Docker-isolated execution model and headless CLI make the system suitable for integration into existing CI/CD pipelines.
- **Safety at scale:** sandboxing with CPU/RAM limits and timeouts contains resource usage, which is essential for multi-user or server-side operation.
- **Cost efficiency:** dual-model routing keeps inference costs manageable as usage grows.
- **Constraints:** quality depends on the underlying LLMs and on the reliability of synthesized tests; complex, domain-specific defects may still require human oversight, consistent with the human-supervising-agent model.

## 7. Entrepreneurship Opportunity
*(Rubric: Entrepreneurship Opportunity)*
- **Product model:** CodeAgent is positioned as a **SaaS** debugging product with a built-in ROI dashboard to demonstrate value.
- **Target market:** software SMEs and engineering teams seeking to cut debugging overhead and standardize QA evidence.
- **Value proposition:** measurable time and cost savings per debugging session, plus exportable QA audit reports for enterprise transparency.
- **Path to market:** CI/CD integration (e.g., Jenkins or GitHub Actions) and the headless CLI lower adoption friction for existing toolchains.

## 8. Conclusions & Future Work
CodeAgent demonstrates that a large language model, when **constrained within a Docker sandbox** and **driven by a ReAct reasoning loop**, can autonomously manage the software repair lifecycle — analyzing, fixing, and verifying code with minimal human intervention. By combining self-verification, deterministic tool control, cost-aware model routing, and zero-shot test synthesis, it converts the everyday burden of debugging into an automated, auditable process so teams can "stop debugging and start building."

Forward-looking enhancements suggested by the presentation include:
1. **Deeper CI/CD integration** (e.g., Jenkins or GitHub Actions) for fully automated repair within delivery pipelines, deploying CodeAgent as an automated QA engineer.
2. **Broader language and framework support** beyond the demonstrated Python workflow.
3. **Richer enterprise reporting and ROI analytics** to strengthen the SaaS offering.

## 9. Quality Gate Before Finalizing
*(Rubric: Content and Clarity, Presentation Skills)*
- The essay follows the presentation's flow: problem, agentic solution, architecture, security, demo, ROI, and conclusion.
- Source evidence is an **audio-derived transcript** ([transcripts/15_GOU_YUHAN.txt](../../transcripts/15_GOU_YUHAN.txt)) **cross-validated against on-screen slides** (extracted via the frame/OCR pipeline). Slide evidence confirmed the technical stack (DeepSeek-V4-Pro/Flash, ReAct state machine, ephemeral Docker sandbox with 1 CPU / 512 MB RAM / 30 s limits, PyTest-enforced TDD) and the ROI figures (4.5 hours saved, RM225, up to 30% debugging-overhead reduction).
- No technologies, metrics, or architecture beyond those stated by the presenter have been invented.
