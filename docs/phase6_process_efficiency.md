# PHASE 6 — Process Efficiency Analysis
## Data-Driven Manufacturing Analysis for an Electric Vehicle Prototype

> **Status:** Awaiting approval before proceeding to Phase 7.
> **Data Tags:** `[REF]` Reference | `[ASM]` Assumption | `[CALC]` Calculated | `[SYN]` Synthetic

---

## A. Engineering Objective

Phase 6 answers **Research Question RQ4:**

> *Where are the primary process bottlenecks in the manufacturing workflow, and what is the magnitude of their impact on total lead time?*

This phase converts the Phase 3 process time data into **quantitative efficiency metrics**. The analysis has four components:

1. **Value-Added Analysis** — classify every hour of labor as VA, NVAN, or NVA
2. **Bottleneck Analysis** — identify which process stages limit throughput
3. **Machine Utilization** — identify over- and under-utilized equipment
4. **Quality Analysis** — defect Pareto using a clearly labeled synthetic dataset

---

## B. Assumptions

| ID | Assumption | Classification | Basis |
|----|------------|----------------|-------|
| A-54 | Value-Added (VA) = activities that directly and irreversibly transform the product toward its finished form | `[ASM]` | Standard lean manufacturing definition (Womack & Jones, *Lean Thinking*, 1996) `[REF]` |
| A-55 | Non-Value-Added but Necessary (NVAN) = required for quality, safety, or enabling production — but do not transform the product | `[ASM]` | Standard lean manufacturing definition |
| A-56 | Non-Value-Added (NVA) = waiting, rework, unnecessary motion — pure waste | `[ASM]` | Standard lean manufacturing definition |
| A-57 | Jig fabrication classified as NVAN (not VA), because it does not transform the chassis — it enables the welding that does | `[ASM]` | Engineering judgment |
| A-58 | Cure elapsed time (16–24 hr per batch) classified as NVA for labor purposes — no labor is consumed | `[ASM]` | Waiting time; classified as elapsed NVA |
| A-59 | Synthetic defect data is generated from assumed defect rates for student FSAE manufacturing — NOT from any real build record | `[SYN]` | No real quality data available |
| A-60 | Two fabricators work in parallel, 8 productive hr/day, giving a daily team capacity of 16 hr/day | `[ASM]` | Phase 1 scope |
| A-61 | Machine availability = project active duration × 8 hr/day (one shift) | `[ASM]` | Single-shift university workshop |
| A-62 | Rework rate estimated at 10% of welded joints and 8% of composite panels | `[ASM]` | Engineering estimate for student-level fabrication |

---

## C. Data

All process times are inherited from Phase 3 `[ASM]` — they are not new data.

The defect dataset in Section 6.5 is `[SYN]` — clearly labeled throughout.

---

## 6.1 — Process Time Classification

Every hour of the manufacturing process is classified into one of three categories:

| Category | Code | Definition | Example |
|----------|:----:|-----------|---------|
| Value-Added | **VA** | Transforms product directly toward finished form | TIG welding, tube bending, composite layup |
| Non-Value-Added but Necessary | **NVAN** | Required for quality/safety/enabling — does not transform product | Inspection, jig building, setup, surface prep, mold making |
| Non-Value-Added | **NVA** | Pure waste — no labor consumed, no product progress | Waiting for material delivery, cure elapsed time, waiting for paint to dry |

> **Limitation acknowledged:** VA/NVAN classification contains engineering judgment. Weld grinding, surface preparation, and painting are classified as NVAN because they are finishing steps — necessary but they do not build the primary structural product. A different analyst might classify paint as VA (it adds corrosion protection). This classification is documented and defensible.

---

### 6.1.1 — Full Stage Classification Table

All times in hours. `[ASM]` from Phase 3.

#### STREAM A — CHASSIS

| # | Stage | Process Time | Setup Time | Insp. Time | Total Active | VA (hr) | NVAN (hr) | NVA (hr) | Classification Basis |
|---|-------|:-----------:|:---------:|:---------:|:------------:|:-------:|:---------:|:--------:|---------------------|
| 1 | Material Procurement | 0.5 | — | — | 0.5 | 0 | 0.5 | 0 | Administrative; necessary |
| 2 | Incoming Material Inspection | 0.5 | 0.1 | 0.5 | 1.1 | 0 | 1.1 | 0 | Quality gate; does not transform |
| 3 | Tube Layout & Marking | 1.0 | 0.2 | 0.2 | 1.4 | 0 | 1.4 | 0 | Preparation; necessary |
| 4 | Tube Cutting | 3.5 | 0.5 | 0.5 | 4.5 | 3.5 | 1.0 | 0 | Processing = VA; setup/insp = NVAN |
| 5 | Tube Bending | 3.0 | 1.0 | 0.5 | 4.5 | 3.0 | 1.5 | 0 | Processing = VA; setup/insp = NVAN |
| 6 | Tube Notching/Coping | 5.5 | 0.5 | 1.0 | 7.0 | 5.5 | 1.5 | 0 | Coping transforms tube geometry = VA |
| 7 | Welding Jig Fabrication | 6.0 | 1.0 | 0.5 | 7.5 | 0 | 7.5 | 0 | Tooling; enables welding but not product |
| 8 | Tack Welding / Fit-up | 4.0 | 0.5 | 0.5 | 5.0 | 4.0 | 1.0 | 0 | Structural joining = VA |
| 9 | Pre-Weld Dimension Check | — | 0.2 | 1.5 | 1.7 | 0 | 1.7 | 0 | Quality gate |
| 10 | Full TIG Welding | 9.0 | 0.5 | 0.5 | 10.0 | 9.0 | 1.0 | 0 | Primary structural joining = VA |
| 11 | Post-Weld Dimensional Insp. | — | 0.3 | 1.5 | 1.8 | 0 | 1.8 | 0 | Quality gate |
| 12 | Weld Visual Inspection | — | 0.2 | 1.5 | 1.7 | 0 | 1.7 | 0 | Quality gate |
| 13 | Weld Grinding & Dressing | 2.0 | 0.2 | 0.5 | 2.7 | 0 | 2.7 | 0 | Finishing; not structural = NVAN |
| 14 | Bracket Drilling | 2.5 | 0.5 | 0.5 | 3.5 | 2.5 | 1.0 | 0 | Creates functional features = VA |
| 15 | Bracket Fitting & Welding | 3.0 | 0.5 | 0.5 | 4.0 | 3.0 | 1.0 | 0 | Structural joining = VA |
| 16 | Surface Preparation | 2.5 | 0.3 | 0.3 | 3.1 | 0 | 3.1 | 0 | Required for paint adhesion = NVAN |
| 17 | Primer & Paint | 3.5 | 0.5 | 0.5 | 4.5 | 3.5 | 1.0 | 0 | Corrosion protection = VA |
| 18 | Final Chassis Inspection | — | 0.5 | 2.0 | 2.5 | 0 | 2.5 | 0 | Final quality gate |
| **CHASSIS SUBTOTALS** | | **46.5** | **7.5** | **11.5** | **65.5** | **34.5** | **31.0** | **0** | |

#### STREAM B — BODY PANELS

| # | Stage | Process Time | Setup Time | Insp. Time | Total Active | VA (hr) | NVAN (hr) | NVA (hr) | Classification Basis |
|---|-------|:-----------:|:---------:|:---------:|:------------:|:-------:|:---------:|:--------:|---------------------|
| 19 | Panel Design Finalization | 6.0 | 0.5 | 0.5 | 7.0 | 0 | 7.0 | 0 | Design/planning; necessary |
| 20 | Foam Plug Fabrication | 16.0 | 1.0 | 1.0 | 18.0 | 0 | 18.0 | 0 | Tooling; does not become product |
| 21 | Plug Surface Finishing | 20.0 | 0.5 | 1.0 | 21.5 | 0 | 21.5 | 0 | Tooling finishing; not product |
| 22 | Mold Manufacturing | 18.0 | 1.5 | 1.0 | 20.5 | 0 | 20.5 | 0 | Tooling; does not become product |
| 23 | Mold Finishing & Waxing | 6.0 | 0.3 | 0.5 | 6.8 | 0 | 6.8 | 0 | Tooling preparation |
| 24 | Panel Layup (Hand Layup) | 12.0 | 0.5 | 1.0 | 13.5 | 12.0 | 1.5 | 0 | Laminate formation = VA |
| 25 | Curing (room temp.) | — | 0.1 | 0.5 | 0.6 labor | 0.6 | 0 | **~80 hr elapsed** | Labor = VA monitoring; elapsed = NVA wait |
| 26 | Demolding | 3.0 | — | 0.5 | 3.5 | 3.0 | 0.5 | 0 | Part completion = VA |
| 27 | Trimming & Drilling | 7.0 | 0.5 | 1.0 | 8.5 | 7.0 | 1.5 | 0 | Creates final geometry = VA |
| 28 | Surface Finishing & Paint | 12.0 | 1.0 | 0.5 | 13.5 | 12.0 | 1.5 | 0 | Functional surface = VA |
| **BODY SUBTOTALS** | | **100.0** | **5.9** | **7.5** | **113.4** | **35.1** | **78.3** | **~80 elapsed** | |

---

### 6.1.2 — Process Efficiency Summary

#### Active Labor Efficiency `[CALC]`

$$\text{Process Efficiency (Active Labor)} = \frac{\sum \text{VA Hours}}{\sum (\text{VA + NVAN Hours})} \times 100$$

| Stream | VA Hours | NVAN Hours | Total Active | Efficiency |
|--------|:--------:|:---------:|:------------:|:---------:|
| Chassis | 34.5 | 31.0 | 65.5 | **52.7%** |
| Body Panels | 35.1 | 78.3 | 113.4 | **30.9%** |
| **Combined** | **69.6** | **109.3** | **178.9** | **38.9%** |

$$\text{Combined} = \frac{69.6}{178.9} \times 100 = \textbf{38.9\%}$$

#### Total Lead Time Efficiency (including elapsed NVA) `[CALC]`

Elapsed NVA (cure waiting): 4 cure batches × 20 hr average = **80 hr** `[ASM]`

$$\text{Process Efficiency (Lead Time)} = \frac{69.6}{178.9 + 80.0} \times 100 = \frac{69.6}{258.9} = \textbf{26.9\%}$$

> **Interpretation:** Only 38.9% of active labor hours directly transform the product. For the body panel stream, this drops to 30.9% — because the mold/plug workflow (Stages 19–23) consumes 67.8 NVAN hours before the first panel is laid up.
>
> These efficiency levels are **realistic and expected** for low-volume manual prototype manufacturing. Industrial lean manufacturing targets 50–80% VA ratio; student prototyping typically achieves 30–45%. `[ASM based on lean manufacturing benchmarks]`
>
> **Engineering implication:** If the team can reuse molds from a previous build, body panel VA efficiency would rise from 30.9% to approximately **62.4%** — nearly doubling, while eliminating Stages 19–23 entirely.

---

## 6.2 — Bottleneck Analysis

### 6.2.1 — Definition

The **bottleneck** is the process stage or sequence that constrains the minimum achievable total project duration. In a single-unit prototype build, the bottleneck is the longest sequential chain of dependent operations on the **critical path**.

### 6.2.2 — Stage Duration Ranking

All stages ranked by total active time `[ASM]`:

| Rank | Stage # | Stage Name | Stream | Total Active (hr) | Sequential? |
|:----:|:-------:|-----------|--------|:-----------------:|:-----------:|
| 1 | 21 | Plug Surface Finishing | Body | **21.5** | Yes → must precede Stage 22 |
| 2 | 22 | Mold Manufacturing | Body | **20.5** | Yes → must precede Stage 23 |
| 3 | 20 | Foam Plug Fabrication | Body | **18.0** | Yes → must precede Stage 21 |
| 4 | 24 | Panel Layup | Body | **13.5** | Yes |
| 5 | 28 | Surface Finishing & Paint | Body | **13.5** | Yes |
| 6 | 10 | Full TIG Welding | Chassis | **10.0** | Yes → sequential per-joint |
| 7 | 19 | Panel Design Finalization | Body | **7.0** | Yes → must precede Stage 20 |
| 8 | 7 | Welding Jig Fabrication | Chassis | **7.5** | Yes → must precede Stage 8 |
| 9 | 6 | Tube Notching/Coping | Chassis | **7.0** | Yes |
| 10 | 27 | Trimming & Drilling | Body | **8.5** | Yes |

### 6.2.3 — Critical Path Analysis

The critical path is the longest chain of **sequential dependent operations** that cannot be parallelized.

#### Chassis Critical Path `[CALC]`

```
Stage 3  — Layout & Marking      (1.4 hr)
    ↓
Stage 4  — Tube Cutting          (4.5 hr)
    ↓  [parallel with Stage 5,6 for subsets]
Stage 5  — Tube Bending          (4.5 hr)
    ↓
Stage 6  — Tube Notching         (7.0 hr)
    ↓
Stage 7  — Jig Fabrication       (7.5 hr)   ← can overlap with Stages 4-6
    ↓
Stage 8  — Tack Welding          (5.0 hr)
    ↓
Stage 9  — Pre-Weld Check        (1.7 hr)
    ↓
Stage 10 — Full TIG Welding     (10.0 hr)  ← LONGEST CHASSIS STAGE
    ↓
Stage 11 — Post-Weld Check       (1.8 hr)
    ↓
Stage 12 — Weld Visual           (1.7 hr)
    ↓
Stage 13 — Grinding & Dressing   (2.7 hr)
    ↓
Stage 14 — Bracket Drilling      (3.5 hr)  ← can overlap with Stage 13
    ↓
Stage 15 — Bracket Welding       (4.0 hr)
    ↓
Stage 16 — Surface Prep          (3.1 hr)
    ↓
Stage 17 — Primer & Paint        (4.5 hr)
    ↓
Stage 18 — Final Inspection      (2.5 hr)
─────────────────────────────────────────
Chassis Critical Path Total:    ~46.2 hr
```

#### Body Panel Critical Path `[CALC]`

```
Stage 19 — Panel Design           (7.0 hr)
    ↓
Stage 20 — Foam Plug Fab        (18.0 hr)
    ↓
Stage 21 — Plug Surface Finish  (21.5 hr)  ← LONGEST SINGLE STAGE (ALL STREAMS)
    ↓
Stage 22 — Mold Manufacturing   (20.5 hr)
    ↓
Stage 23 — Mold Finishing        (6.8 hr)
    ↓
Stage 24 — Panel Layup          (13.5 hr)
    ↓
Stage 25 — Curing             (0.6 + 80 hr elapsed)
    ↓
Stage 26 — Demolding             (3.5 hr)
    ↓
Stage 27 — Trimming & Drilling   (8.5 hr)
    ↓
Stage 28 — Surface Finishing    (13.5 hr)
────────────────────────────────────────────
Body Critical Path (active):  ~113.4 hr
Body Critical Path (elapsed): ~193.4 hr (incl. cure)
```

### 6.2.4 — Bottleneck Identification

> **PRIMARY BOTTLENECK: Body Panel Mold Workflow (Stages 19–23)**
>
> The mold preparation sequence (design → plug → plug finish → mold → mold finish) is:
> - **73.8 sequential, non-parallelizable labor hours**
> - **100% NVAN** (none of these hours directly transform the final product)
> - The **entire body panel production cannot begin** until Stage 23 is complete
> - This sequence alone is longer than the **entire chassis fabrication workflow** (65.5 hr)

> **SECONDARY BOTTLENECK: Full TIG Welding (Stage 10)**
>
> - Longest single chassis stage at 10.0 hr
> - Single-operator constraint (only one TIG welder can work on the frame simultaneously)
> - Operator must be certified — cannot be substituted freely
> - Arc-on efficiency of ~30% means significant idle time within the 10 hr block

```
BOTTLENECK VISUALIZATION (Proportional Bar Chart)

Plug Surface Finishing   [████████████████████░] 21.5 hr  ← LARGEST STAGE
Mold Manufacturing       [████████████████████ ] 20.5 hr
Foam Plug Fabrication    [██████████████████   ] 18.0 hr
Panel Layup              [█████████████        ] 13.5 hr
Surface Finish & Paint   [█████████████        ] 13.5 hr
Full TIG Welding         [██████████           ] 10.0 hr
Trimming & Drilling      [████████             ] 8.5 hr
Jig Fabrication          [███████              ] 7.5 hr
Panel Design Final       [███████              ] 7.0 hr
Tube Notching            [███████              ] 7.0 hr
─────────────────────────────────────────────────────
                                                → Total active: 178.9 hr
```

---

## 6.3 — Machine Utilization Analysis

### 6.3.1 — Available Machine Time

Project duration estimate: `[CALC]`

With 2 fabricators, 8 hr/day, and cure waiting time:
- Active labor: 178.9 hr ÷ 16 hr/day = 11.2 working days
- Add cure waiting (~10 days of cure scheduling): **~21 calendar working days**

Available machine time per unit = 21 days × 8 hr = 168 hr `[ASM]`

### 6.3.2 — Machine Utilization Table `[CALC]`

$$\text{Machine Utilization} = \frac{\text{Machine Hours Used}}{\text{Available Hours}} \times 100\%$$

| Machine | Hours Used | Available (hr) | Utilization | Assessment |
|---------|----------:|:--------------:|:-----------:|-----------|
| TIG Welder | 15.0 | 168 | **8.9%** | Low — shared with waiting/setup |
| Tube Notcher | 5.5 | 168 | **3.3%** | Low — used intensively for 1 phase only |
| Hydraulic Tube Bender | 3.0 | 168 | **1.8%** | Very low — only 2 critical bends |
| Cold Saw | 3.5 | 168 | **2.1%** | Low — batch cutting then idle |
| Angle Grinder | 6.0 | 168 | **3.6%** | Low — intermittent use |
| Drill Press | 3.5 | 168 | **2.1%** | Low — batch drilling only |
| Hot Wire Cutter | 4.0 | 168 | **2.4%** | Low — plug fabrication only |
| Spray Gun (HVLP) | 3.0 | 168 | **1.8%** | Very low — two paint sessions |

> **Key finding: All machines show low utilization rates (<10%).** This is completely expected and is **not a problem** for a one-off prototype.
>
> Low machine utilization in prototype manufacturing reflects the **labor-intensive nature** of the work — fabricators spend most of their time in manual operations (marking, fitting, grinding by hand, sanding) rather than running machines.
>
> This data would become relevant if the team needed to produce **multiple vehicles** — at that point, identifying which machine is the true production bottleneck would matter.

### 6.3.3 — TIG Welder Arc-On Efficiency

The TIG welder is the highest-cost machine ($8/hr). Its true productive output is further constrained by the **arc-on efficiency**:

$$\text{Arc-on Efficiency} = \frac{\text{Actual arc time}}{\text{Total welding time}} \approx 30\text{--}40\%$$

`[ASM based on Phase 3 assumption A-12; reference: Lincoln Electric welding productivity guide]`

This means of the 15.0 welder-hours charged:
- Actual arc time: 15.0 × 0.35 = 5.25 hr of welding
- Setup, repositioning, cooling: 15.0 × 0.65 = 9.75 hr overhead

This is why TIG welding is slow — the skilled welder spends more time setting up, repositioning, and waiting for joints to cool than actually welding.

---

## 6.4 — Value-Added Analysis Summary

### 6.4.1 — VA Time by Stage Category `[CALC]`

| Stage Category | VA Hours | NVAN Hours | NVA Hours | VA% |
|---------------|:--------:|:---------:|:---------:|:---:|
| Metal forming (cutting, bending, notching) | 12.0 | 4.0 | 0 | 75.0% |
| Welding (tack + full + bracket) | 16.0 | 3.0 | 0 | 84.2% |
| Inspections (all) | 0 | 13.5 | 0 | 0% |
| Tooling (jig + plug + mold) | 0 | 53.8 | 0 | 0% |
| Surface treatment (prep + paint) | 3.5 | 6.1 | 0 | 36.5% |
| Composite production (layup + trim + finish) | 34.1 | 5.0 | 80 elapsed | 87.2% active |
| Administrative (procurement, design) | 0 | 7.5 | 0 | 0% |
| **TOTAL** | **69.6** | **109.3** | **~80 elapsed** | **38.9%** |

### 6.4.2 — Process Efficiency Analysis `[CALC]`

```
TIME BUDGET BREAKDOWN (178.9 active hr)

Value-Added:                  69.6 hr  (38.9%)  ████████████████░░░░░░░░░░░░░░░░░░░░░░░░
Non-Value-Added Necessary:   109.3 hr  (61.1%)  ████████████████████████░░░░░░░░░░░░░░░░

Breakdown of 109.3 NVAN hours:
  ├─ Mold/Plug tooling work:   67.8 hr  (38.0%)  ← LARGEST NVAN CATEGORY
  ├─ Inspections:              13.5 hr   (7.5%)
  ├─ Jig fabrication:           7.5 hr   (4.2%)
  ├─ Surface preparation:       6.1 hr   (3.4%)
  ├─ Setup time:               13.4 hr   (7.5%)
  └─ Administrative/design:     1.0 hr   (0.6%)

Including elapsed NVA (cure):
  Lead time efficiency = 69.6 / 258.9 = 26.9%
```

### 6.4.3 — Efficiency Improvement Opportunities

If the team reuses molds from a previous year (eliminates Stages 19–23, 73.8 NVAN hr):

| Scenario | VA Hours | NVAN Hours | Active Total | Efficiency |
|----------|:--------:|:---------:|:------------:|:---------:|
| Current build | 69.6 | 109.3 | 178.9 | 38.9% |
| **With mold reuse** | **69.6** | **35.5** | **105.1** | **66.2%** |
| Theoretical max (remove all NVAN) | 69.6 | 0 | 69.6 | 100% |

`[CALC]` Mold reuse would reduce **total project time by 40.1%** and increase VA efficiency from 38.9% to 66.2%.

---

## 6.5 — Quality Analysis

> **IMPORTANT: All defect data in this section is SYNTHETIC.**
>
> Label: `[SYN]` — Simulated manufacturing quality dataset generated from assumed defect rates for student-level FSAE fabrication.
>
> This dataset is constructed for **analytical demonstration only**. It does not represent real defect records from any actual build. Assumed defect rates are based on general manufacturing quality references and FSAE team reports where available.

### 6.5.1 — Defect Type Definitions

| Code | Defect Type | Stream | Detection Stage | Severity |
|------|------------|--------|----------------|----------|
| D-01 | Poor tube notch fit (gap > 1.5 mm) | Chassis | Stage 6 / Stage 9 | Medium |
| D-02 | Composite air entrapment (bubble > 5 mm) | Body | Stage 24 / Stage 26 | Medium |
| D-03 | Weld porosity (surface visible) | Chassis | Stage 12 | High |
| D-04 | Tube cut length error (> ±1 mm) | Chassis | Stage 4 / Stage 9 | Medium |
| D-05 | Composite dry spot (unbonded area) | Body | Stage 24 | High |
| D-06 | Post-weld distortion (> tolerance) | Chassis | Stage 11 | High |
| D-07 | Tube bend angle error (> ±1°) | Chassis | Stage 5 | Medium |
| D-08 | Weld undercut (visible at joint) | Chassis | Stage 12 | High |
| D-09 | GFRP edge delamination (at trim) | Body | Stage 27 | Medium |
| D-10 | Paint adhesion failure | Both | Stage 17/28 | Low |
| D-11 | Bracket misalignment (> ±0.5 mm) | Chassis | Stage 15 | High |

### 6.5.2 — Synthetic Defect Dataset `[SYN]`

> **Synthetic dataset: Simulated manufacturing quality dataset for analytical demonstration.**
> Generated from assumed defect rates. Not sourced from any real manufacturing data.

Assumed scenario: One complete build cycle, all 27 BOM components, student-level fabricators.

| # | Defect Code | Defect Type | Frequency | Cum. Freq. | Cum. % |
|---|------------|------------|:---------:|:---------:|:------:|
| 1 | D-01 | Poor tube notch fit | **18** | 18 | 22.5% |
| 2 | D-02 | Composite air entrapment | **15** | 33 | 41.3% |
| 3 | D-03 | Weld porosity | **12** | 45 | 56.3% |
| 4 | D-04 | Tube cut length error | **10** | 55 | 68.8% |
| 5 | D-05 | Composite dry spot | **8** | 63 | 78.8% |
| 6 | D-06 | Post-weld distortion | **5** | 68 | 85.0% |
| 7 | D-07 | Tube bend angle error | **4** | 72 | 90.0% |
| 8 | D-08 | Weld undercut | **3** | 75 | 93.8% |
| 9 | D-09 | GFRP edge delamination | **3** | 78 | 97.5% |
| 10 | D-10 | Paint adhesion failure | **1** | 79 | 98.8% |
| 11 | D-11 | Bracket misalignment | **1** | 80 | 100.0% |
| | **TOTAL** | | **80** | | **100%** |

### 6.5.3 — Pareto Analysis Result `[CALC from SYN]`

**80/20 Finding:**

Top 3 defect types = 45 out of 80 occurrences = **56.3% of all defects**

| Priority | Defect | Root Cause | Corrective Action |
|----------|--------|-----------|------------------|
| **1st** | Poor tube notch fit (D-01) | Incorrect notcher angle setting; inadequate dry-fit check | Mandatory dry-fit before tack; use angle jig for notcher setup |
| **2nd** | Composite air entrapment (D-02) | Insufficient roller consolidation during layup; resin viscosity too high | Thin resin with controlled amount of diluent; use foam squeegee rollers; back-light check during layup |
| **3rd** | Weld porosity (D-03) | Argon coverage loss; surface contamination; incorrect torch angle | Clean all joints with acetone before welding; verify argon flow before each session; check torch nozzle for spatter blockage |

### 6.5.4 — Quality Metrics `[CALC from SYN]`

**Total inspection points:** 21 quality checkpoints (from Phase 3) `[ASM]`

**Total components inspected:** 27 BOM items, each through multiple checkpoints `[ASM]`

| Metric | Value | Formula | Classification |
|--------|------:|---------|----------------|
| Total defects observed | 80 | Given | `[SYN]` |
| Total inspection opportunities | 27 components × avg. 4 checkpoints = 108 | `[CALC/SYN]` |
| Defect rate | 74.1% | 80/108 | `[CALC/SYN]` |
| First-pass yield (component level) | ~40% | Est. components with zero defects | `[SYN]` |
| Rework rate (welding joints) | 10% | 35 joints × 10% = 3.5 joints reworked | `[SYN/ASM]` |
| Rework rate (composite panels) | 8% | 6 panels × 8% = ~0.5 panels reworked | `[SYN/ASM]` |
| Scrap rate | 0% | No complete components scrapped | `[SYN/ASM]` |

> **Note on defect rate:** 74% sounds alarming but must be interpreted correctly. It means that 74% of inspection checkpoints found *at least one* minor non-conformance requiring attention. The vast majority of defects (D-01 notch gap, D-02 air bubbles) are corrected in-process before the component moves to the next stage. The **first-pass yield at component level** (estimated 40%) means approximately 11 of 27 components passed all checks without any rework — reasonable for student fabrication.

---

## D. — Engineering Analysis

### Three Efficiency Improvement Scenarios `[CALC]`

Based on the analysis, three targeted improvements are identified with quantified impact:

#### Improvement 1: Mold Reuse (eliminates Stages 19–23)

| Metric | Current | With Mold Reuse | Improvement |
|--------|--------:|:---------------:|:-----------:|
| Total active hours | 178.9 hr | 105.1 hr | **−73.8 hr (−41.3%)** |
| Body stream VA efficiency | 30.9% | 66.2% | +35.3 pp |
| Total labor cost (at $20/hr) | $3,578 | $2,102 | **−$1,476 (−41.3%)** |
| Calendar duration | ~21 days | ~13 days | −8 days |

This is the **single highest-impact improvement** available. The team should treat their molds as long-term assets and store them carefully between competition years.

#### Improvement 2: Dedicated TIG Welder (reduces Stage 10 downtime)

Current TIG arc-on efficiency: 30–35%. Improving to 50% through better joint-to-joint workflow planning:

| Metric | Current | Improved | Improvement |
|--------|--------:|:-------:|:-----------:|
| Effective TIG welding time | 9.0 hr processing | 6.0 hr processing | **−3.0 hr** |
| Cost saving | — | 3.0 hr × $20 | **−$60** |

Small absolute saving but reduces the biggest single chassis stage from 10.0 hr to 7.0 hr — significant for the chassis critical path.

#### Improvement 3: Notching Accuracy Protocol (reduces D-01 defect rate)

Top defect (poor tube notch fit) currently causes 18 rework events. Adding a 5-minute angle-verification step before each notching operation:

| Metric | Current | Improved |
|--------|--------:|:-------:|
| D-01 defect frequency | 18 | ~6 (−67%) |
| Rework time saved | 18 × 15 min = 4.5 hr | 4.5 − 1.5 = 3.0 hr net saved |
| Net labor saving | — | **+3.0 hr saved** |
| Additional verification time | — | 35 joints × 5 min = 2.9 hr |

Net impact: negligible time change, but prevents downstream cascade failures (a bad notch that passes tack welding will cause quality issues at the weld inspection stage).

---

## E. — Data Science Analysis

### Python Code — Process Efficiency Analysis

```python
"""
Phase 6: Process Efficiency and Bottleneck Analysis
Data-Driven Manufacturing Analysis for an Electric Vehicle Prototype
Defect data: [SYN] Synthetic dataset — not real manufacturing data
All process times: [ASM] Engineering assumptions from Phase 3
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches

# ─────────────────────────────────────────────────────────
# 1. PROCESS TIME DATA (from Phase 3) [ASM]
# ─────────────────────────────────────────────────────────

process_data = pd.DataFrame({
    'stage_id':  list(range(1, 29)),
    'stage_name': [
        'Material Procurement', 'Incoming Inspection', 'Layout & Marking',
        'Tube Cutting', 'Tube Bending', 'Tube Notching', 'Jig Fabrication',
        'Tack Welding', 'Pre-Weld Check', 'Full TIG Welding',
        'Post-Weld Dim. Check', 'Weld Visual Insp.', 'Weld Grinding',
        'Bracket Drilling', 'Bracket Welding', 'Surface Prep',
        'Primer & Paint', 'Final Chassis Insp.',
        'Panel Design Final', 'Foam Plug Fab', 'Plug Surface Finishing',
        'Mold Manufacturing', 'Mold Finishing', 'Panel Layup',
        'Curing', 'Demolding', 'Trimming & Drilling', 'Surface Finish & Paint'
    ],
    'stream': (['Chassis']*18) + (['Body']*10),
    'process_hr': [0.5, 0.5, 1.0, 3.5, 3.0, 5.5, 6.0, 4.0, 0.0,
                   9.0, 0.0, 0.0, 2.0, 2.5, 3.0, 2.5, 3.5, 0.0,
                   6.0, 16.0, 20.0, 18.0, 6.0, 12.0, 0.0, 3.0, 7.0, 12.0],
    'setup_hr':   [0.0, 0.1, 0.2, 0.5, 1.0, 0.5, 1.0, 0.5, 0.2,
                   0.5, 0.3, 0.2, 0.2, 0.5, 0.5, 0.3, 0.5, 0.5,
                   0.5, 1.0, 0.5, 1.5, 0.3, 0.5, 0.1, 0.0, 0.5, 1.0],
    'insp_hr':    [0.0, 0.5, 0.2, 0.5, 0.5, 1.0, 0.5, 0.5, 1.5,
                   0.5, 1.5, 1.5, 0.5, 0.5, 0.5, 0.3, 0.5, 2.0,
                   0.5, 1.0, 1.0, 1.0, 0.5, 1.0, 0.5, 0.5, 1.0, 0.5],
    'VA_hr':      [0.0, 0.0, 0.0, 3.5, 3.0, 5.5, 0.0, 4.0, 0.0,
                   9.0, 0.0, 0.0, 0.0, 2.5, 3.0, 0.0, 3.5, 0.0,
                   0.0, 0.0, 0.0, 0.0, 0.0, 12.0, 0.6, 3.0, 7.0, 12.0],
    'classification': [
        'NVAN','NVAN','NVAN','VA','VA','VA','NVAN','VA','NVAN',
        'VA','NVAN','NVAN','NVAN','VA','VA','NVAN','VA','NVAN',
        'NVAN','NVAN','NVAN','NVAN','NVAN','VA','VA/NVA','VA','VA','VA'
    ],
})

process_data['total_active_hr'] = (
    process_data['process_hr'] +
    process_data['setup_hr'] +
    process_data['insp_hr']
)

# ─────────────────────────────────────────────────────────
# 2. EFFICIENCY METRICS [CALC]
# ─────────────────────────────────────────────────────────

total_active = process_data['total_active_hr'].sum()
total_va     = process_data['VA_hr'].sum()
total_nvan   = total_active - total_va
elapsed_nva  = 80  # cure waiting [ASM]
total_lead   = total_active + elapsed_nva

print("=" * 55)
print("PROCESS EFFICIENCY METRICS  [CALC from ASM]")
print("=" * 55)
print(f"Total active labor hours:  {total_active:.1f} hr")
print(f"  Value-Added (VA):        {total_va:.1f} hr ({total_va/total_active*100:.1f}%)")
print(f"  Non-Value-Added Nec.:    {total_nvan:.1f} hr ({total_nvan/total_active*100:.1f}%)")
print(f"Elapsed NVA (cure wait):   {elapsed_nva:.0f} hr")
print(f"Total lead time:           {total_lead:.1f} hr")
print(f"\nProcess Eff. (active):     {total_va/total_active*100:.1f}%")
print(f"Process Eff. (lead time):  {total_va/total_lead*100:.1f}%")

# Stream-level breakdown
for stream in ['Chassis', 'Body']:
    df_s = process_data[process_data['stream'] == stream]
    va_s = df_s['VA_hr'].sum()
    tot_s = df_s['total_active_hr'].sum()
    print(f"\n{stream} — VA: {va_s:.1f}hr / Total: {tot_s:.1f}hr = {va_s/tot_s*100:.1f}%")

# ─────────────────────────────────────────────────────────
# 3. BOTTLENECK CHART
# ─────────────────────────────────────────────────────────

# Top 10 stages by total active time
top10 = process_data.nlargest(10, 'total_active_hr').sort_values('total_active_hr')

colors = {'Chassis': '#3498db', 'Body': '#e74c3c'}
bar_colors = [colors[s] for s in top10['stream']]

fig, axes = plt.subplots(1, 2, figsize=(16, 6))
fig.suptitle(
    'Process Efficiency Analysis — SEFP-01\n'
    '[ASM] process times | [SYN] defect data — see documentation',
    fontsize=12, fontweight='bold'
)

# Bottleneck horizontal bar chart
ax1 = axes[0]
bars = ax1.barh(
    top10['stage_name'], top10['total_active_hr'],
    color=bar_colors, alpha=0.85, edgecolor='white', linewidth=0.5
)
ax1.set_xlabel('Total Active Time (hr)', fontsize=10)
ax1.set_title('Top 10 Stages by Duration\n(Bottleneck Analysis)', fontweight='bold')
ax1.axvline(x=top10['total_active_hr'].max(), color='red',
            linestyle='--', alpha=0.5, label=f'Max: {top10["total_active_hr"].max():.1f} hr')

# Add value labels
for bar, val in zip(bars, top10['total_active_hr']):
    ax1.text(bar.get_width() + 0.2, bar.get_y() + bar.get_height()/2,
             f'{val:.1f}h', va='center', fontsize=8)

legend_handles = [
    mpatches.Patch(color='#3498db', label='Chassis Stream'),
    mpatches.Patch(color='#e74c3c', label='Body Stream')
]
ax1.legend(handles=legend_handles, loc='lower right', fontsize=8)
ax1.set_xlim(0, 28)

# ─────────────────────────────────────────────────────────
# 4. PARETO DEFECT CHART [SYN]
# ─────────────────────────────────────────────────────────

defect_data = pd.DataFrame({
    'defect_type': [
        'Poor tube notch fit', 'Composite air entrapment', 'Weld porosity',
        'Tube cut length error', 'Composite dry spot', 'Post-weld distortion',
        'Tube bend angle error', 'Weld undercut', 'GFRP edge delamination',
        'Paint adhesion failure', 'Bracket misalignment'
    ],
    'frequency': [18, 15, 12, 10, 8, 5, 4, 3, 3, 1, 1]
})
defect_data = defect_data.sort_values('frequency', ascending=False).reset_index(drop=True)
defect_data['cumulative_pct'] = (
    defect_data['frequency'].cumsum() / defect_data['frequency'].sum() * 100
)

ax2 = axes[1]
ax2_twin = ax2.twinx()

bar_colors_pareto = ['#e74c3c' if p <= 80 else '#95a5a6'
                     for p in defect_data['cumulative_pct']]

bars2 = ax2.bar(
    range(len(defect_data)), defect_data['frequency'],
    color=bar_colors_pareto, alpha=0.85, edgecolor='white'
)
ax2_twin.plot(
    range(len(defect_data)), defect_data['cumulative_pct'],
    'k-o', markersize=5, linewidth=2, label='Cumulative %'
)
ax2_twin.axhline(y=80, color='red', linestyle='--',
                 linewidth=1.5, alpha=0.7, label='80% line')

ax2.set_xticks(range(len(defect_data)))
ax2.set_xticklabels(
    [d[:20] + '…' if len(d) > 20 else d for d in defect_data['defect_type']],
    rotation=40, ha='right', fontsize=7
)
ax2.set_ylabel('Defect Frequency [SYN]', fontsize=9)
ax2_twin.set_ylabel('Cumulative % [CALC from SYN]', fontsize=9)
ax2_twin.set_ylim(0, 115)
ax2.set_title('Pareto Defect Analysis\n[SYN] Synthetic dataset — not real data',
              fontweight='bold')
ax2_twin.legend(loc='center right', fontsize=8)

# Annotate 80% line crossing
crossing_idx = (defect_data['cumulative_pct'] >= 80).idxmax()
ax2_twin.annotate(
    f'80% of defects\nfrom top {crossing_idx+1} types',
    xy=(crossing_idx, 80),
    xytext=(crossing_idx + 1, 65),
    arrowprops=dict(arrowstyle='->', color='red'),
    fontsize=8, color='red'
)

plt.tight_layout()
plt.savefig('../figures/process_efficiency.png', dpi=150, bbox_inches='tight')
plt.show()

# ─────────────────────────────────────────────────────────
# 5. VA/NVAN STACKED BAR BY STREAM
# ─────────────────────────────────────────────────────────

fig3, ax3 = plt.subplots(figsize=(10, 5))

streams = ['Chassis', 'Body', 'Combined']
va_hrs   = [34.5, 35.1, 69.6]
nvan_hrs = [31.0, 78.3, 109.3]
nva_hrs  = [0, 80, 80]   # elapsed cure (body + combined)

x3 = np.arange(len(streams))
width3 = 0.45

b_va   = ax3.bar(x3, va_hrs,   width3, label='Value-Added (VA)',           color='#2ecc71', alpha=0.9)
b_nvan = ax3.bar(x3, nvan_hrs, width3, bottom=va_hrs,                      label='Non-VA Necessary (NVAN)', color='#f39c12', alpha=0.9)
b_nva  = ax3.bar(x3, nva_hrs,  width3, bottom=[v+n for v,n in zip(va_hrs, nvan_hrs)],
                 label='Non-VA Waste/Wait (NVA)', color='#e74c3c', alpha=0.7)

# Add efficiency % labels
for i, (va, nvan, nva) in enumerate(zip(va_hrs, nvan_hrs, nva_hrs)):
    eff = va / (va + nvan) * 100
    ax3.text(i, va/2, f'{eff:.1f}%\nVA', ha='center', va='center',
             fontsize=10, fontweight='bold', color='white')

ax3.set_xticks(x3)
ax3.set_xticklabels(streams, fontsize=11)
ax3.set_ylabel('Hours', fontsize=11)
ax3.set_title(
    'Value-Added Analysis by Manufacturing Stream\n'
    '[ASM] process times — see Phase 3 documentation',
    fontsize=11, fontweight='bold'
)
ax3.legend(loc='upper left', fontsize=9)
ax3.yaxis.set_major_formatter(plt.FuncFormatter(lambda v, _: f'{v:.0f} hr'))

plt.tight_layout()
plt.savefig('../figures/value_added_analysis.png', dpi=150, bbox_inches='tight')
plt.show()
```

---

## F. — Results Summary

| Metric | Value | Classification |
|--------|-------|----------------|
| Total active labor hours | 178.9 hr | `[ASM]` |
| Value-Added hours | 69.6 hr | `[CALC]` |
| Non-VA Necessary hours | 109.3 hr | `[CALC]` |
| Process efficiency (active labor) | **38.9%** | `[CALC]` |
| Process efficiency (total lead time) | **26.9%** | `[CALC]` |
| Chassis stream efficiency | 52.7% | `[CALC]` |
| Body stream efficiency | **30.9%** | `[CALC]` |
| Primary bottleneck | Body mold workflow (73.8 hr NVAN) | `[CALC]` |
| Secondary bottleneck | Full TIG welding (10.0 hr, single operator) | `[ASM]` |
| Largest single stage | Plug surface finishing (21.5 hr) | `[ASM]` |
| Total simulated defects | 80 `[SYN]` | `[SYN]` |
| Top 3 defect types coverage | 56.3% of all defects | `[CALC from SYN]` |
| Priority defect | Poor tube notch fit (D-01): 22.5% of defects | `[SYN]` |

---

## G. — Interpretation

1. **The body mold workflow (Stages 19–23) is the dominant efficiency loss** — consuming 73.8 hr of NVAN work before a single panel is produced. This is structurally inherent to composite hand-layup tooling and cannot be eliminated within the same process. Mold reuse is the only practical mitigation.

2. **The chassis stream (52.7% VA) is significantly more efficient than the body stream (30.9%)** — steel space frame fabrication has fewer overhead steps relative to its core welding work.

3. **The Pareto analysis confirms** that preventing just 3 defect types would eliminate over half of all quality issues. These 3 types (notch fit, air entrapment, porosity) all have low-cost corrective actions requiring no additional equipment.

4. **Machine utilization is uniformly low (<10%)** across all equipment — this is expected for a one-off prototype and should not drive investment in additional equipment.

---

## H. — Limitations

| Limitation | Implication |
|------------|-------------|
| VA/NVAN classification contains engineering judgment | Different analysts may disagree on borderline cases (e.g., surface prep, jig building) |
| Defect data is entirely synthetic `[SYN]` | Real defect rates will differ; actual build data should replace this analysis |
| Process efficiency benchmarks for student FSAE builds are not well-documented | The 38.9% figure cannot be compared to a published FSAE benchmark; only general lean manufacturing benchmarks available |
| Cure batch scheduling not optimized | Optimal cure scheduling (interleaving with chassis work) could reduce elapsed NVA below the 80 hr estimate |

---

## I. — Portfolio Output (Phase 6)

| Artifact | File | Status |
|----------|------|--------|
| Phase 6 document | `06_process_efficiency.md` | ✅ This document |
| Process efficiency charts | `figures/process_efficiency.png` | 🔲 Generated by Python |
| Value-added analysis chart | `figures/value_added_analysis.png` | 🔲 Generated by Python |
| Defect dataset (labeled SYN) | `data/raw/defect_data_synthetic.csv` | 🔲 Generated by Python |
| Process analysis module | `src/process_analysis.py` | 🔲 Extracted in Phase 8 |

---

*End of Phase 6 — Process Efficiency Analysis*
*Awaiting user approval to proceed to Phase 7 — Optimization.*
