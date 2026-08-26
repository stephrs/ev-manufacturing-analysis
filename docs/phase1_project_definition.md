# PHASE 1 — Project Definition
## Data-Driven Manufacturing Analysis for an Electric Vehicle Prototype

> **Status:** Awaiting approval before proceeding to Phase 2.
> **Data Classification:** All values below are explicitly labeled as Reference, Assumption, or Calculated.

---

## A. Engineering Objective

This phase establishes the **foundations** of the project:
- What vehicle concept is being studied
- Why this concept was chosen
- What manufacturing problem is being investigated
- What the project scope is
- What assumptions are made at the outset
- What research questions will guide the analysis

---

## 1.1 — Problem Context

### 1.1.1 Vehicle Concept Selected

**Concept: Student Electric Formula Prototype (SEFP)**

This project studies a **single-seat, open-wheel electric formula prototype** modeled on the Formula SAE Electric (FSAE-E) class of student competition vehicles. This class is directly comparable to what student EV engineering teams build.

**Justification for this concept:**

| Reason | Explanation |
|--------|-------------|
| Realistic scope | FSAE-E vehicles are built by student teams with real budgets, real tools, and real constraints |
| Excellent literature | SAE, ASME, and academic journals have documented FSAE manufacturing extensively |
| Design tension | The vehicle demands lightweight, structural integrity, low cost, and manufacturability simultaneously — exactly the trade-off this project investigates |
| Portfolio relevance | Directly analogous to what the target EV student engineering team builds |
| Data accessibility | Reference vehicles (FSAE-E rulebook, published team reports) provide credible baseline parameters |

**What this vehicle is NOT:**
- Not a production EV (Tesla, BYD)
- Not a full road-legal vehicle
- Not an autonomous vehicle
- Not a heavy-duty EV

Keeping the scope narrow makes the analysis technically credible and achievable.

---

### 1.1.2 Why Body and Chassis Are the Focus

The body and chassis of an EV prototype are the **primary structural and manufacturing challenge** for a student team, for the following reasons:

**1. They define the entire vehicle architecture.**
The chassis determines where the battery, motor, suspension, and driver sit. Every other system mounts to the chassis. A design mistake in the chassis propagates to every other system.

**2. They represent the largest fraction of non-electrical manufacturing effort.**
For a student FSAE-E team, body and chassis fabrication typically consumes the majority of workshop hours before electrical integration begins. *(Assumption: based on documented FSAE team reports; no proprietary data used.)*

**3. They are where material selection decisions have the most leverage.**
Choosing between steel, aluminum, and composite has the largest impact on vehicle mass, cost, and manufacturability — all critical for EV performance.

**4. Lightweight structures directly improve EV range and performance.**
For an EV, every kilogram of structural mass costs battery energy. Reducing chassis and body mass improves range efficiency without any powertrain changes.

**Reference:** Sharma, S. et al. (2021). *Lightweight design strategies for electric vehicle structures.* ScienceDirect — This confirms that structural lightweighting is a primary lever in EV energy efficiency.

---

### 1.1.3 Why Lightweight Materials Matter for EVs

The relationship between vehicle mass and range is quantifiable.

For a simplified electric vehicle, the energy required to travel a distance $d$ at constant speed against rolling resistance is:

$$E_{rolling} = \mu \cdot m \cdot g \cdot d$$

where:
- $\mu$ = rolling resistance coefficient (dimensionless)
- $m$ = vehicle mass (kg)
- $g$ = gravitational acceleration (9.81 m/s²)
- $d$ = distance (m)

**Implication:** Mass reduction linearly reduces energy consumption. For a vehicle with a fixed battery capacity, this directly extends range. For a race prototype, reduced mass also improves acceleration, braking, and cornering.

This is not the case for internal combustion engines to the same degree, because ICE fuel energy density is so high that small mass changes matter less. Battery energy density is far lower, making mass a critical design variable.

**Reference:** U.S. Department of Energy, Office of Energy Efficiency & Renewable Energy. *Vehicle Weight Reduction.* [energy.gov] — Confirms that every 10% mass reduction improves EV energy efficiency by approximately 6–8%.

---

### 1.1.4 Why Manufacturing Cost and Efficiency Matter for a Student Team

Student EV teams operate under severe resource constraints:

| Constraint | Typical Impact |
|------------|----------------|
| Annual budget (USD) | Often $5,000–$30,000 total, shared across all subsystems |
| Workshop hours | Limited by academic calendar, shared tools |
| Skill level | Undergraduate students, not professional machinists |
| Lead time | Competition deadlines are fixed |
| Machine availability | Shared university workshop equipment |

*Classification: Assumption based on publicly available FSAE team budgets and Formula Student competition rules documentation.*

Under these constraints, choosing the wrong material or manufacturing process can cause:
- Cost overruns that eliminate other subsystems
- Time overruns that miss the competition deadline
- Quality failures that compromise structural safety
- Rework that multiplies labor hours

**Manufacturing optimization is therefore not an academic exercise — it is a survival constraint for the team.**

---

## 1.2 — Problem Statement

> **The manufacturing of the body and chassis of a student electric formula prototype involves simultaneous trade-offs between cost, mass, structural performance, manufacturing time, and manufacturability. Optimizing any single variable in isolation produces an infeasible or suboptimal design. A systematic, data-driven approach is required to identify the manufacturing configuration that achieves the best overall balance across all relevant criteria under realistic student team constraints.**

### Trade-off Illustration

| If we optimize ONLY for... | We risk... |
|---------------------------|------------|
| Lowest cost | Too heavy → poor EV range and performance |
| Lowest weight | Too expensive → over budget; or difficult to manufacture |
| Highest strength | Heavier material, longer machining time, higher cost |
| Fastest manufacturing | Low-quality joints, insufficient inspection |
| Best manufacturability | May compromise performance targets |

This confirms why a **multi-criteria, quantitative approach** is necessary.

---

## 1.3 — Research Questions

The following six research questions will guide the analysis through all project phases:

| # | Research Question | Project Phase |
|---|-------------------|---------------|
| RQ1 | What manufacturing processes are appropriate for fabricating the body and chassis of this EV prototype, given student team constraints? | Phase 3 — Manufacturing Process |
| RQ2 | Which structural material provides the best balance of mass, cost, strength, and manufacturability for a student FSAE-E chassis and body? | Phase 4 — Material Selection |
| RQ3 | Which cost components contribute most significantly to total manufacturing cost, and which components offer the greatest cost-reduction potential? | Phase 5 — Cost Analysis |
| RQ4 | Where are the primary process bottlenecks in the manufacturing workflow, and what is the magnitude of their impact on total lead time? | Phase 6 — Process Efficiency |
| RQ5 | Can a formal optimization model identify a manufacturing configuration that simultaneously reduces cost, mass, and manufacturing time relative to the baseline? | Phase 7 — Optimization |
| RQ6 | What is the recommended manufacturing configuration, and what trade-offs does it accept? | Phase 8 — Recommendation |

---

## 1.4 — Project Scope

### Included in Scope

| Domain | Included Items |
|--------|---------------|
| **Structure** | Main chassis frame, cross members, suspension mounts, battery tray, body panels, nose, floor pan, roll hoop structure |
| **Materials** | Mild steel, aluminum alloy (6061-T6 / 7075-T6), carbon fiber composite (CFRP), fiberglass composite (GFRP) |
| **Manufacturing Processes** | Cutting, bending/forming, welding (TIG/MIG), bonding (composite), drilling, machining (basic), surface treatment, assembly, inspection |
| **Cost Analysis** | Material cost, labor cost, machine cost, energy cost, tooling cost, consumables, scrap and waste |
| **Analytics** | Descriptive statistics, cost modeling, process time analysis, bottleneck analysis, sensitivity analysis, multi-criteria decision analysis, optimization |
| **Quality** | Dimensional inspection, weld quality checkpoints, defect classification, first-pass yield (simulated dataset) |

### Excluded from Scope

| Excluded Item | Reason for Exclusion |
|---------------|----------------------|
| Battery cell chemistry and pack design | Specialist electrochemistry domain; separate subsystem requiring different expertise and data |
| Motor electromagnetic design | Electrical engineering domain; not related to body/chassis manufacturing |
| Full suspension kinematics | Requires ADAMS/Simpack or equivalent; beyond manufacturing scope |
| CFD aerodynamics | Requires dedicated CFD solver and validated geometry; out of scope for manufacturing study |
| Full FEA structural validation | Would require certified mesh and loading cases; flagged as future work |
| Crash certification / homologation | Requires physical testing to regulatory standards; not applicable to student prototype |
| Powertrain integration details | Motor, inverter, BMS detailed design excluded; mounting points included |
| Supply chain lead time modeling | Stochastic supply chain simulation is a separate discipline; noted as future work |

**Note on FEA:** Basic structural reasoning (section modulus, bending stiffness estimates) may be included in material selection to justify design assumptions. This is distinct from full certified FEA.

---

## B. — Explicit Assumptions

All assumptions are recorded here. They will be referenced throughout the project.

| ID | Assumption | Basis | Impact |
|----|------------|-------|--------|
| A-01 | Vehicle is a single-seat open-wheel formula prototype | FSAE-E class rules | Defines vehicle geometry envelope |
| A-02 | Target total vehicle mass: 230–280 kg (including battery and driver) | FSAE-E competitive benchmarks; published team reports | Sets mass budget for chassis and body |
| A-03 | Chassis mass target: 25–35 kg (space frame) | FSAE-E benchmarks | Drives material and section sizing |
| A-04 | Body panel mass target: 8–15 kg | Engineering estimate for minimal aero body | Drives body material selection |
| A-05 | Total manufacturing budget (chassis + body only): USD 3,000–6,000 | Representative FSAE-E team chassis subsystem budgets | Cost constraint for optimization |
| A-06 | Labor rate: USD 15–25/hour | Student team context; no professional labor | Affects labor cost calculations |
| A-07 | Machine cost rates derived from university workshop hourly rates | Assumption; varies by institution | Affects machine cost calculations |
| A-08 | All manufacturing is performed in a university workshop | Student team context | Limits available equipment |
| A-09 | Annual production quantity: 1 unit (prototype) | Student competition cycle | Eliminates economy-of-scale calculations |
| A-10 | Quality inspection standards based on SAE/FSAE structural requirements | FSAE rules, SAE J-series references | Sets minimum structural acceptance criteria |
| A-11 | No automated manufacturing (CNC, robotics) assumed unless specifically available | University workshop context | Increases labor hours |
| A-12 | Material prices are USD-denominated, 2023–2024 reference year | Online material databases; to be cited per material | Price basis for cost model |

---

## C. — Data Classification Framework

This project uses four data types. **Every data point throughout the project will be labeled with one of these tags:**

| Tag | Meaning | Example |
|-----|---------|---------|
| `[REF]` | Value sourced from a published reference | Density of 6061-T6 aluminum from ASM Handbook |
| `[ASM]` | Engineering assumption with documented rationale | Scrap rate of 8% for TIG welding operations |
| `[CALC]` | Derived mathematically from REF or ASM values | Total material cost = quantity × unit price × (1 + scrap rate) |
| `[SYN]` | Synthetic/simulated data generated for analytical demonstration | Simulated defect dataset generated from assumed defect rates |

**No synthetic data will be presented as real manufacturing data.**

---

## D. — Engineering Analysis (Phase 1 Scope)

### Vehicle Concept Justification Summary

The FSAE-E prototype concept was selected against three alternatives:

| Alternative | Reason Not Selected |
|-------------|---------------------|
| Full urban commuter EV | Too large; manufacturing scope becomes unmanageable; no realistic budget analogue |
| Electric go-kart | Too simple; insufficient engineering depth for portfolio demonstration |
| Electric motorcycle frame | Single-track dynamics complicate structural requirements; less relevant to team context |
| FSAE-E prototype (SELECTED) | ✅ Appropriate scope, documented references, student team relevance, multiple material options |

---

## E. — Data Science Methodology (Phase 1 Preview)

The quantitative methods to be used across the project are:

| Phase | Method |
|-------|--------|
| Material Selection (Ph. 4) | Multi-Criteria Decision Analysis (MCDA) with weighted scoring; sensitivity analysis |
| Cost Analysis (Ph. 5) | Bottom-up cost modeling; cost breakdown structure; scenario comparison |
| Process Analysis (Ph. 6) | Process time analysis; utilization rate; value-added ratio; Pareto chart for defects |
| Optimization (Ph. 7) | Weighted multi-objective optimization; scipy.optimize or linear programming; Pareto frontier |
| Validation (throughout) | Dimensional/unit consistency checks; mass balance check; cost balance check |

**No machine learning classifiers or neural networks are planned.** The problem does not warrant them, and their inclusion would reduce rather than demonstrate engineering credibility.

---

## F. — Results (Phase 1 Output)

### Project Definition Summary

| Item | Decision |
|------|----------|
| Vehicle concept | Single-seat open-wheel student electric formula prototype (FSAE-E class) |
| Manufacturing focus | Chassis (space frame) and body panels |
| Material candidates | Mild steel, 6061-T6 aluminum, 7075-T6 aluminum, CFRP, GFRP |
| Manufacturing process candidates | TIG welding (steel/aluminum), composite hand layup, resin infusion |
| Cost framework | Bottom-up: material + labor + machine + energy + tooling + scrap |
| Optimization approach | Multi-objective: minimize cost, mass, manufacturing time simultaneously |
| Data strategy | Engineering references + clearly labeled assumptions + synthetic dataset |
| Analytical tools | Python (pandas, numpy, scipy, matplotlib, plotly), Excel |

---

## G. — Interpretation

Phase 1 confirms that this project has:

1. **A well-defined, bounded problem** — not attempting to model a full production vehicle
2. **A clear engineering motivation** — mass-cost-time trade-offs are real and consequential for student teams
3. **Credible reference material** — FSAE-E is extensively documented in SAE and academic literature
4. **A rigorous data classification system** — prevents fabricated data from being presented as fact
5. **A coherent methodology map** — each phase builds on the previous

---

## H. — Limitations of Phase 1

| Limitation | Implication |
|------------|-------------|
| Vehicle specification not yet finalized | Section dimensions and mass targets are provisional; will be refined in Phase 2 |
| Material prices not yet sourced | Prices will be cited to specific 2023–2024 sources in Phase 4 |
| No real team manufacturing data available | Synthetic dataset will be used; clearly labeled throughout |
| FSAE rules version not pinned | 2023–2024 FSAE rulebook will be used as reference in Phase 2 |
| Labor rates are highly institution-specific | Sensitivity analysis in Phase 5 will show the impact of labor rate variation |

---

## I. — Portfolio Output (Phase 1)

The following artifacts should be created for the portfolio after Phase 1 approval:

| File | Content |
|------|---------|
| `README.md` | Project overview (to be completed after all phases) |
| `01_problem_definition.md` | This document (refined and formatted) |
| `references/phase1_references.md` | Full citation list for all Phase 1 references |
| `data/assumptions_register.csv` | Machine-readable register of all assumptions (ID, description, value, basis, impact) |

---

## Open Questions for User Approval

Before proceeding to Phase 2, please confirm or modify the following decisions:

| # | Question | Default Decision |
|---|----------|-----------------|
| Q1 | Vehicle concept: FSAE-E formula prototype? | ✅ Recommended — proceed with this |
| Q2 | Chassis type: steel space frame as the baseline? | ✅ Yes — aluminum and composite as alternatives |
| Q3 | Manufacturing context: university workshop (no CNC/robotics)? | ✅ Yes — consistent with student team |
| Q4 | Budget scope: USD 3,000–6,000 for chassis + body only? | Modify if your team's actual budget is known |
| Q5 | Labor rate: USD 15–25/hour (student volunteer rate)? | Modify if institution-specific rate is known |
| Q6 | Language of documentation: English throughout? | ✅ Yes |
| Q7 | Primary Python environment: Jupyter Notebook? | ✅ Yes — with modular .py source files |

---

*End of Phase 1 — Project Definition*
*Awaiting user approval to proceed to Phase 2 — Vehicle Body & Chassis Architecture.*
