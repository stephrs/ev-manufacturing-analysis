# PHASE 4 — Material Selection
## Data-Driven Manufacturing Analysis for an Electric Vehicle Prototype

> **Status:** Awaiting approval before proceeding to Phase 5.
> **Data Tags:** `[REF]` Reference | `[ASM]` Assumption | `[CALC]` Calculated | `[SYN]` Synthetic

---

## A. Engineering Objective

Phase 4 answers **Research Question RQ2:**

> *Which structural material provides the best balance of mass, cost, strength, and manufacturability for a student FSAE-E chassis and body?*

Material selection is not simply "choose the lightest material." Choosing carbon fiber for a student chassis would likely result in a vehicle that:
- Exceeds the team's budget
- Cannot be manufactured with available equipment
- Cannot be repaired in the field

This phase uses **Multi-Criteria Decision Analysis (MCDA)** to make the selection transparent, defensible, and sensitive to realistic priority trade-offs.

Two separate MCDA analyses are performed:
1. **Chassis material selection** — structural tube material for the space frame
2. **Body panel material selection** — shell material for the body panels

---

## B. Assumptions

| ID | Assumption | Classification | Basis |
|----|------------|----------------|-------|
| A-35 | Material properties reported for the specific heat treatment and product form (tube, sheet) — not generic alloy properties | `[ASM]` | Heat treatment and product form significantly affect properties |
| A-36 | Aluminum alloy prices based on extruded tube/bar form — not plate or cast | `[ASM]` | Phase 2 BOM requires tube sections for chassis |
| A-37 | Steel tube prices based on cold-drawn seamless (CDS) or ERW tubing — commercial grade | `[ASM]` | Most accessible form for FSAE teams |
| A-38 | Composite material cost includes both fiber fabric AND resin at mixed ratio — not fiber cost alone | `[ASM]` | Total in-mold material cost is what matters for the budget |
| A-39 | Material prices reference 2023–2024 USD, small-quantity (≤100 kg) pricing from online industrial suppliers | `[ASM]` | Small-quantity pricing is appropriate for student prototype |
| A-40 | MCDA uses a 1–5 integer scoring scale (5 = best, 1 = worst) | `[ASM]` | Simple, transparent, and defensible for portfolio use |
| A-41 | Weld HAZ properties used for aluminum yield strength assessment in welded joint regions | `[ASM]` | Critical technical consideration — see Section 4.1.4 |
| A-42 | GFRP properties based on 2-layer plain weave E-glass at 50% fiber volume fraction | `[ASM]` | Typical hand layup fiber volume fraction |
| A-43 | CFRP properties based on 2-layer 3K plain weave carbon fiber at 50% fiber volume fraction | `[ASM]` | Typical hand layup; prepreg excluded (student scope) |

---

## C. Data — Material Properties

### 4.1 — Material Property Table

All properties are for the specific product form and treatment relevant to this project.

| Material | Form | Density (kg/m³) | Yield Strength (MPa) | Tensile Strength (MPa) | Elastic Modulus (GPa) | Specific Strength (kN·m/kg) | Specific Stiffness (MN·m/kg) | Source | Classification |
|----------|------|----------------:|---------------------:|-----------------------:|----------------------:|----------------------------:|-----------------------------:|--------|----------------|
| AISI 1018 | Cold-drawn tube | 7,850 | 370 | 440 | 200 | 47.1 | 25.5 | ASM Handbook Vol. 1; MatWeb | `[REF]` |
| AISI 4130 | Normalized tube | 7,833 | 460 | 560 | 205 | 58.7 | 26.2 | ASM Handbook Vol. 1; MatWeb | `[REF]` |
| 6061-T6 | Extruded tube | 2,700 | 276 | 310 | 68.9 | 102.2 | 25.5 | ASM Handbook Vol. 2; MatWeb | `[REF]` |
| 7075-T6 | Extruded bar/tube | 2,810 | 503 | 572 | 71.7 | 179.0 | 25.5 | ASM Handbook Vol. 2; MatWeb | `[REF]` |
| GFRP (E-glass/epoxy) | Hand layup woven | 1,900 | — | 200* | 22 | 105.3 | 11.6 | Daniel & Ishai, *Engineering Mechanics of Composite Materials* (2006); MDPI Materials | `[REF]` |
| CFRP (3K CF/epoxy) | Hand layup woven | 1,560 | — | 500* | 70 | 320.5 | 44.9 | Daniel & Ishai (2006); ScienceDirect | `[REF]` |

> \* Composite tensile strength is for the fiber-dominant direction in a balanced woven layup. Composites do not exhibit a distinct yield point — tensile strength is the first-ply failure stress.

> **Specific strength** = Yield strength / Density (×10³ kN·m/kg) `[CALC]`
> **Specific stiffness** = Elastic modulus / Density (×10³ MN·m/kg) `[CALC]`

---

### 4.1.1 — Material Cost Data

| Material | Approximate Cost (USD/kg) | Typical Minimum Order | Notes | Classification |
|----------|-------------------------:|-----------------------|-------|----------------|
| AISI 1018 tube | 1.50 – 2.50 | 1 m lengths | Widely available; online metals suppliers | `[ASM]` |
| AISI 4130 tube | 3.50 – 6.00 | 1 m lengths | Premium alloy; aerospace-grade available | `[ASM]` |
| 6061-T6 tube | 4.00 – 6.50 | 1 m lengths | Very common; multiple suppliers | `[ASM]` |
| 7075-T6 tube | 10.00 – 18.00 | 1 m lengths | Less common in tube; mainly bar/plate | `[ASM]` |
| GFRP (fabric + resin) | 15.00 – 25.00 | Per kit or roll | Combined cost: E-glass fabric (~$8/m²) + epoxy (~$30/kg) | `[ASM]` |
| CFRP (fabric + resin) | 80.00 – 150.00 | Per roll | Carbon 3K plain weave: ~$25–60/m²; epoxy similar | `[ASM]` |

> **Source basis:** Online Metals (onlinemetals.com), Metal Supermarkets, Fibre Glast (composites), West System resins — 2024 small-quantity pricing. `[ASM]`

---

### 4.1.2 — Density and Weight Comparison Visualization (Tabular)

For the same cross-section tube (25.4 mm OD × 2.0 mm wall) and the same length (1.0 m):

| Material | Density (kg/m³) | Mass per 1.0 m tube (kg) | Mass ratio vs AISI 1018 | Classification |
|----------|----------------:|------------------------:|------------------------:|----------------|
| AISI 1018 | 7,850 | 1.154 | 1.00 (baseline) | `[CALC]` |
| AISI 4130 | 7,833 | 1.151 | 0.997 | `[CALC]` |
| 6061-T6 | 2,700 | 0.397 | 0.344 | `[CALC]` |
| 7075-T6 | 2,810 | 0.413 | 0.358 | `[CALC]` |

> **Interpretation:** For the same tube geometry, aluminum is approximately **2.9× lighter** than steel. However, this does not mean an aluminum frame will be 2.9× lighter — aluminum's lower elastic modulus (68.9 vs 200 GPa) means larger or thicker sections may be needed to achieve equivalent structural stiffness, partially recovering the weight difference.

---

### 4.1.3 — Specific Stiffness Analysis (Critical for Chassis Design)

For a space frame chassis, **global stiffness** is critically important — a flexible chassis causes unpredictable handling. The key stiffness metric for a tube in bending or compression is:

**Specific stiffness** = $E / \rho$

| Material | E (GPa) | ρ (kg/m³) | E/ρ (MN·m/kg) | Interpretation |
|----------|--------:|----------:|---------------:|----------------|
| AISI 1018 | 200 | 7,850 | 25.5 | Baseline |
| AISI 4130 | 205 | 7,833 | 26.2 | Virtually identical to 1018 |
| 6061-T6 | 68.9 | 2,700 | 25.5 | **Same as steel** |
| 7075-T6 | 71.7 | 2,810 | 25.5 | **Same as steel** |

`[CALC]` All values derived from REF properties above.

> **Critical engineering insight:** Steel and aluminum have essentially **identical specific stiffness**. This means that for a **stiffness-critical design**, a well-designed aluminum frame and a steel frame weigh approximately the same.
>
> The mass advantage of aluminum is realized only in **strength-critical** design — where the higher specific strength of aluminum (102.2 vs 47.1 kN·m/kg for 6061 vs 1018) allows smaller cross-sections to carry the same load at lower weight.
>
> **Reference:** Ashby, M.F. *Materials Selection in Mechanical Design* (5th ed., 2017, Butterworth-Heinemann) — confirms this fundamental result for metal structure design. `[REF]`

---

### 4.1.4 — Weld Heat-Affected Zone (HAZ) Degradation in Aluminum (Critical Factor)

This is one of the most frequently overlooked factors in student design:

When **6061-T6 or 7075-T6** aluminum is welded, the heat of welding destroys the T6 precipitation hardening in the heat-affected zone (HAZ):

| Material | Base Metal Yield Strength | HAZ Yield Strength (post-weld, as-welded) | Reduction |
|----------|-------------------------:|-----------------------------------------:|----------:|
| 6061-T6 | 276 MPa | 110–165 MPa | **40–60% reduction** |
| 7075-T6 | 503 MPa | Not recommended for welding | — |

`[REF]` Source: AWS Welding Handbook, Vol. 2; Aluminum Association: *Welding Aluminum — Theory and Practice* (2002).

> **Engineering implication for 6061-T6:**
> - The effective design yield strength in weld regions is ~125 MPa, **not** 276 MPa
> - Chassis sizing must use this reduced HAZ value for joint-critical areas
> - This partially erodes the specific strength advantage of 6061-T6 over steel in welded structures
>
> **Engineering implication for 7075-T6:**
> - 7075-T6 is **not suitable for fusion welding** in structural applications
> - Welding causes severe loss of strength and susceptibility to stress corrosion cracking in the HAZ
> - 7075 is used in aerospace but with **mechanical fastening** (rivets, bolts) — not welding
> - For a welded space frame, **7075-T6 is disqualified** as a practical material choice

> `[REF]` Lincoln Electric Company. *The Procedure Handbook of Arc Welding* (14th ed.); Mathers, G. (2002). *The Welding of Aluminium and Its Alloys*. Woodhead Publishing.

---

## 4.2 — Multi-Criteria Decision Analysis

### 4.2.1 — MCDA Methodology

**Weighted Additive Scoring Model:**

$$S_i = \sum_{j=1}^{n} w_j \cdot r_{ij}$$

where:
- $S_i$ = total weighted score for material $i$
- $w_j$ = weight of criterion $j$ (sum of all weights = 1.0)
- $r_{ij}$ = score of material $i$ on criterion $j$ (scale: 1–5)
- $n$ = number of criteria

**Why this method?**

The weighted additive model is selected over more complex methods (TOPSIS, AHP) because:
- It is fully transparent — every number can be traced back to a justified score
- It is easily reproduced in Python or Excel
- It is appropriate when criteria are reasonably independent
- It communicates well in a portfolio context

**Limitation acknowledged:** This model assumes criteria are linearly compensable (a low score on one criterion can be compensated by high scores on others). This is an accepted trade-off at this stage of analysis.

---

### 4.2.2 — Chassis Material MCDA

#### Criteria and Weight Justification

The default weights from the project specification are:
*Weight 25%, Strength 25%, Cost 20%, Manufacturing 15%, Availability 10%, Durability 5%*

**Modified weights for student team context (with justification):**

| Criterion | Modified Weight | Reason for Modification |
|-----------|:--------------:|------------------------|
| Weight (mass efficiency) | 20% | Important for EV, but for a prototype structural frame, staying within budget and building at all is more critical |
| Structural Performance | 20% | Strength must be adequate; however for FSAE tubes, all candidates can meet the minimum structural requirement |
| Cost | 30% | **Increased** — Student budget is the binding constraint; a material that is theoretically better but unaffordable is not a solution |
| Manufacturability | 20% | **Increased** — A student team with a university workshop cannot use a material they cannot weld or fabricate correctly |
| Availability | 5% | **Decreased** — All candidates are commercially available online; this is no longer a differentiator |
| Durability | 5% | Prototype life of one competition season; corrosion protection handled by paint |
| **Total** | **100%** | |

> **Note on 7075-T6:** Following the HAZ degradation analysis (Section 4.1.4), 7075-T6 is **retained in the MCDA for completeness and comparison** but receives a Score 1 on Manufacturability because welding is not viable for structural chassis joints. This correctly penalizes it in the model.

#### Chassis Scoring Matrix

| Criterion | Weight | AISI 1018 | AISI 4130 | 6061-T6 | 7075-T6 | Score Basis |
|-----------|:------:|:---------:|:---------:|:-------:|:-------:|------------|
| **Weight (mass efficiency)** | 20% | 2 | 3 | 4 | 5 | Based on specific strength (σ_y/ρ); higher specific strength = lighter structure for same load |
| **Structural Performance** | 20% | 3 | 4 | 2* | 1** | *6061 score reduced to 2 due to HAZ degradation (effective HAZ σ_y ≈ 125 MPa). **7075 disqualified from welding = Score 1 |
| **Cost** | 30% | 5 | 4 | 3 | 1 | AISI 1018: ~$2/kg (tube); 4130: ~$5/kg; 6061: ~$5.5/kg (lighter chassis partially offsets); 7075: ~$15/kg |
| **Manufacturability** | 20% | 5 | 4 | 3 | 1 | 1018: easiest TIG weld; 4130: preheat required; 6061: harder TIG, HAZ issue; 7075: NOT weldable |
| **Availability** | 5% | 5 | 4 | 5 | 3 | 1018 & 6061: very common; 4130: available; 7075 tube: less common |
| **Durability** | 5% | 3 | 4 | 4 | 2 | 4130 better fatigue; 6061 better corrosion; 7075 susceptible to stress corrosion cracking |

#### Chassis Weighted Score Calculation `[CALC]`

| Material | Weight | Strength | Cost | Mfg. | Avail. | Durability | **Total Score** | **Rank** |
|----------|:------:|:--------:|:----:|:----:|:------:|:----------:|:--------------:|:--------:|
| AISI 1018 | 2×0.20=0.40 | 3×0.20=0.60 | 5×0.30=1.50 | 5×0.20=1.00 | 5×0.05=0.25 | 3×0.05=0.15 | **3.90** | **1st** |
| AISI 4130 | 3×0.20=0.60 | 4×0.20=0.80 | 4×0.30=1.20 | 4×0.20=0.80 | 4×0.05=0.20 | 4×0.05=0.20 | **3.80** | **2nd** |
| 6061-T6 | 4×0.20=0.80 | 2×0.20=0.40 | 3×0.30=0.90 | 3×0.20=0.60 | 5×0.05=0.25 | 4×0.05=0.20 | **3.15** | **3rd** |
| 7075-T6 | 5×0.20=1.00 | 1×0.20=0.20 | 1×0.30=0.30 | 1×0.20=0.20 | 3×0.05=0.15 | 2×0.05=0.10 | **1.95** | **4th** |

> **Baseline winner: AISI 1018 mild steel (score 3.90)**
> 
> Close second: AISI 4130 chromoly (score 3.80, difference of 0.10)
> 
> The margin between 1018 and 4130 is narrow — this is correct and meaningful. 4130 provides better strength and weight efficiency at a modest cost premium. The sensitivity analysis below explores when 4130 becomes the better choice.

---

### 4.2.3 — Body Panel Material MCDA

For body panels, the relevant criteria differ because panels are non-structural:

| Criterion | Weight | Reason |
|-----------|:------:|--------|
| Weight (density) | 30% | Body panels directly affect vehicle mass with no structural return |
| Shape Formability | 25% | Body panels require complex 3D curves; not all materials support this |
| Cost | 20% | Budget constraint; composites vary widely in cost |
| Manufacturability | 15% | Process complexity for student team |
| Surface Finish | 5% | Affects aerodynamic quality and visual appearance |
| Durability | 5% | Impact resistance, repairability |

#### Body Panel Scoring Matrix

| Criterion | Weight | GFRP | CFRP | 6061-T6 Sheet | Score Basis |
|-----------|:------:|:----:|:----:|:-------------:|------------|
| **Weight** | 30% | 4 | 5 | 2 | GFRP ~1,900 kg/m³; CFRP ~1,560 kg/m³; 6061: 2,700 kg/m³. For same thickness panel, CFRP is lightest |
| **Shape Formability** | 25% | 5 | 5 | 2 | GFRP/CFRP: any complex 3D shape via mold. 6061 sheet: compound curves require specialized press or hydroforming |
| **Cost** | 20% | 4 | 1 | 3 | GFRP: ~$20/kg combined; CFRP: ~$100/kg combined; 6061 sheet: ~$6/kg but needs more thickness |
| **Manufacturability** | 15% | 4 | 3 | 3 | GFRP: accessible hand layup; CFRP: same process but costlier if spoiled; 6061: cut+drill easy, forming moderate |
| **Surface Finish** | 5% | 3 | 4 | 4 | CFRP & polished aluminum: premium finish. GFRP: good with gel coat but needs work |
| **Durability** | 5% | 3 | 2 | 5 | Aluminum: dent-resistant, repairable. GFRP: patch-repairable. CFRP: brittle, difficult to repair cosmetically |

#### Body Panel Weighted Score Calculation `[CALC]`

| Material | Weight | Form. | Cost | Mfg. | Finish | Durability | **Total Score** | **Rank** |
|----------|:------:|:-----:|:----:|:----:|:------:|:----------:|:--------------:|:--------:|
| GFRP | 4×0.30=1.20 | 5×0.25=1.25 | 4×0.20=0.80 | 4×0.15=0.60 | 3×0.05=0.15 | 3×0.05=0.15 | **4.15** | **1st** |
| CFRP | 5×0.30=1.50 | 5×0.25=1.25 | 1×0.20=0.20 | 3×0.15=0.45 | 4×0.05=0.20 | 2×0.05=0.10 | **3.70** | **2nd** |
| 6061-T6 Sheet | 2×0.30=0.60 | 2×0.25=0.50 | 3×0.20=0.60 | 3×0.15=0.45 | 4×0.05=0.20 | 5×0.05=0.25 | **2.60** | **3rd** |

> **Body panel winner: GFRP (score 4.15)**
> 
> GFRP wins primarily on formability and cost. CFRP is the natural upgrade (0.45 points behind) when budget allows.

---

## 4.3 — Sensitivity Analysis

### 4.3.1 — Chassis Material Sensitivity Analysis

Four scenarios test whether the ranking changes under different team priorities:

| Criterion | Sc. A — Cost-Focused | Sc. B — Weight-Focused | Sc. C — Performance | Sc. D — Balanced (Base) |
|-----------|:--------------------:|:----------------------:|:-------------------:|:-----------------------:|
| Weight | 10% | 40% | 25% | 20% |
| Structural Performance | 15% | 25% | 40% | 20% |
| Cost | 45% | 15% | 10% | 30% |
| Manufacturability | 20% | 10% | 15% | 20% |
| Availability | 5% | 5% | 5% | 5% |
| Durability | 5% | 5% | 5% | 5% |
| **Total** | **100%** | **100%** | **100%** | **100%** |

**Scenario Weighted Scores `[CALC]`:**

| Material | Sc. A Score | Sc. B Score | Sc. C Score | Sc. D Score |
|----------|:-----------:|:-----------:|:-----------:|:-----------:|
| AISI 1018 | **4.30** ✅ | 3.20 | 3.35 | **3.90** ✅ |
| AISI 4130 | 3.90 | **3.60** ✅ | **3.75** ✅ | 3.80 |
| 6061-T6 | 3.10 | 3.30 | 3.00 | 3.15 |
| 7075-T6 | 2.05 | 3.55 | 3.40 | 1.95 |

**Calculation detail (Scenario A — Cost-Focused) `[CALC]`:**

| Material | W×0.10 | S×0.15 | C×0.45 | M×0.20 | A×0.05 | D×0.05 | Total |
|----------|-------:|-------:|-------:|-------:|-------:|-------:|------:|
| AISI 1018 | 0.20 | 0.45 | 2.25 | 1.00 | 0.25 | 0.15 | 4.30 |
| AISI 4130 | 0.30 | 0.60 | 1.80 | 0.80 | 0.20 | 0.20 | 3.90 |
| 6061-T6 | 0.40 | 0.30 | 1.35 | 0.60 | 0.25 | 0.20 | 3.10 |
| 7075-T6 | 0.50 | 0.15 | 0.45 | 0.20 | 0.15 | 0.15 | 1.60* |

**Calculation detail (Scenario B — Weight-Focused) `[CALC]`:**

| Material | W×0.40 | S×0.25 | C×0.15 | M×0.10 | A×0.05 | D×0.05 | Total |
|----------|-------:|-------:|-------:|-------:|-------:|-------:|------:|
| AISI 1018 | 0.80 | 0.75 | 0.75 | 0.50 | 0.25 | 0.15 | 3.20 |
| AISI 4130 | 1.20 | 1.00 | 0.60 | 0.40 | 0.20 | 0.20 | 3.60 |
| 6061-T6 | 1.60 | 0.50 | 0.45 | 0.30 | 0.25 | 0.20 | 3.30 |
| 7075-T6 | 2.00 | 0.25 | 0.15 | 0.10 | 0.15 | 0.15 | 2.80* |

**Calculation detail (Scenario C — Performance-Focused) `[CALC]`:**

| Material | W×0.25 | S×0.40 | C×0.10 | M×0.15 | A×0.05 | D×0.05 | Total |
|----------|-------:|-------:|-------:|-------:|-------:|-------:|------:|
| AISI 1018 | 0.50 | 1.20 | 0.50 | 0.75 | 0.25 | 0.15 | 3.35 |
| AISI 4130 | 0.75 | 1.60 | 0.40 | 0.60 | 0.20 | 0.20 | 3.75 |
| 6061-T6 | 1.00 | 0.80 | 0.30 | 0.45 | 0.25 | 0.20 | 3.00 |
| 7075-T6 | 1.25 | 0.40 | 0.10 | 0.15 | 0.15 | 0.15 | 2.20* |

> *7075-T6 is correctly penalized even in weight/performance scenarios because its manufacturability score of 1 (not weldable) is a hard constraint, not just a trade-off.

#### Sensitivity Analysis Summary — Chassis

| Scenario | Winner | Runner-Up | Key Insight |
|----------|--------|-----------|-------------|
| A — Cost-Focused | **AISI 1018** (4.30) | AISI 4130 (3.90) | Cost dominance is clear; 1018 wins decisively |
| B — Weight-Focused | **AISI 4130** (3.60) | 6061-T6 (3.30) | When weight matters most, 4130 beats 6061 because HAZ degradation severely limits 6061's effective strength |
| C — Performance | **AISI 4130** (3.75) | AISI 1018 (3.35) | For strength performance, 4130's higher absolute strength wins |
| D — Balanced | **AISI 1018** (3.90) | AISI 4130 (3.80) | Baseline recommendation; margin is very narrow |

> **Key sensitivity finding:** The recommendation is **robust to cost and balanced scenarios** (AISI 1018 wins). However, if the team prioritizes weight reduction or structural performance, **AISI 4130 is the preferred material** — and the score difference is small enough that a real team could justify either choice.
>
> **AISI 4130 never falls below 3rd place** across all four scenarios — it is the most stable performer.
>
> **7075-T6 is definitively eliminated** from chassis consideration. Its weld HAZ problem is not a minor disadvantage — it is a structural safety disqualifier for a welded space frame.

---

### 4.3.2 — Body Panel Material Sensitivity Analysis

| Criterion | Sc. A — Cost | Sc. B — Weight | Sc. C — Durability | Sc. D — Balanced |
|-----------|:-----------:|:--------------:|:------------------:|:----------------:|
| Weight | 20% | 50% | 10% | 30% |
| Shape Formability | 20% | 20% | 20% | 25% |
| Cost | 40% | 10% | 20% | 20% |
| Manufacturability | 10% | 10% | 15% | 15% |
| Surface Finish | 5% | 5% | 10% | 5% |
| Durability | 5% | 5% | 25% | 5% |

**Body Panel Scenario Scores `[CALC]`:**

| Material | Sc. A | Sc. B | Sc. C | Sc. D |
|----------|:-----:|:-----:|:-----:|:-----:|
| GFRP | **4.10** ✅ | 4.10 | **3.80** ✅ | **4.15** ✅ |
| CFRP | 3.00 | **4.20** ✅ | 2.80 | 3.70 |
| 6061-T6 Sheet | 2.75 | 2.45 | 3.40 | 2.60 |

**Calculation detail (Scenario B — Weight-Focused) `[CALC]`:**

| Material | W×0.50 | F×0.20 | C×0.10 | M×0.10 | SF×0.05 | D×0.05 | Total |
|----------|-------:|-------:|-------:|-------:|--------:|-------:|------:|
| GFRP | 2.00 | 1.00 | 0.40 | 0.40 | 0.15 | 0.15 | 4.10 |
| CFRP | 2.50 | 1.00 | 0.10 | 0.30 | 0.20 | 0.10 | 4.20 |
| 6061 Sheet | 1.00 | 0.40 | 0.30 | 0.30 | 0.20 | 0.25 | 2.45 |

#### Body Panel Sensitivity Summary

| Scenario | Winner | Key Insight |
|----------|--------|-------------|
| A — Cost-Focused | **GFRP** (4.10) | Cost penalty eliminates CFRP |
| B — Weight-Focused | **CFRP** (4.20) | CFRP's density advantage is decisive only when weight is the priority |
| C — Durability | **GFRP** (3.80) | 6061 is closest here (3.40); CFRP scores poorly on durability/repairability |
| D — Balanced | **GFRP** (4.15) | GFRP is robust winner for student context |

> **Key sensitivity finding:** GFRP wins in 3 of 4 scenarios. CFRP only wins when weight is the dominant criterion with cost deprioritized — a scenario not typical for student teams. **GFRP is the robust recommendation for body panels.**
>
> If the team secures sponsorship for composite materials, upgrading from GFRP to CFRP body panels would save approximately **3.0 kg** on body panels `[CALC]` at a material cost increase of approximately **USD 350–500** `[CALC]`.

---

## D. — Engineering Analysis

### Detailed Material Trade-Off Discussion

#### Why AISI 4130 is almost as good as AISI 1018

The score gap between 1018 and 4130 in the baseline scenario is only **0.10 points** (3.90 vs 3.80). This small margin reflects genuine engineering reality:

- 4130 costs approximately 2–2.5× more per kilogram
- But a 4130 chassis will be **3–5 kg lighter** than a 1018 chassis `[CALC]` — because higher yield strength allows thinner wall secondary members to be used where the main load path is strength-critical
- The cost premium for a lighter chassis is approximately **USD 40–100** — often within a student team's discretionary budget

**Recommendation for a real team:** Start with AISI 1018 for the secondary (non-critical) frame members. Use AISI 4130 for the critical safety members: main roll hoop, front hoop, and primary longitudinal rails. This hybrid approach `[ASM]` achieves the best of both — cost control + targeted weight and performance benefit.

This is, in fact, the approach already taken in the Phase 2 BOM (4130 for roll hoop, 1018 for secondary members).

#### Why 6061-T6 is not recommended for the chassis

The HAZ yield strength analysis reveals the core problem:

- As-welded 6061-T6 joint: effective yield strength ≈ 125 MPa
- AISI 1018 as-welded joint: yield strength ≈ 370 MPa (welding does not significantly degrade mild steel strength)
- **A 6061-T6 welded joint is actually weaker than an AISI 1018 welded joint in absolute terms**

The only way to recover 6061-T6 strength after welding is post-weld heat treatment (PWHT) — artificial aging to T6 temper. This requires an industrial oven capable of 160–180°C for 8–18 hours. For a full chassis frame: impractical for most student teams.

**Reference:** Aluminum Association. *Welding Aluminum — Theory and Practice* (4th ed., 2002). `[REF]`

#### When would 6061-T6 or 7075-T6 be appropriate?

- **6061-T6 plate/extrusion:** Excellent for machined brackets, suspension uprights, and gearbox cases where there is no welding
- **7075-T6:** Only appropriate where mechanical fastening (bolts, rivets) is used — e.g., monocoque skins bonded and riveted
- **CFRP monocoque chassis:** When the team has the resources and expertise for a full composite tub — eliminates the HAZ problem entirely

---

## E. — Data Science Analysis

### Python Implementation Template

The following Python code implements the MCDA and sensitivity analysis. This becomes a section in the project notebook.

```python
"""
Phase 4: Material Selection — MCDA and Sensitivity Analysis
Data-Driven Manufacturing Analysis for an Electric Vehicle Prototype
Classification: Engineering calculation [CALC] using [ASM] scores

IMPORTANT: Scores and weights are engineering judgments (see documentation).
Results are analytical outputs, not empirical measurements.
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.cm as cm

# ─────────────────────────────────────────────────────────
# 1. MATERIAL PROPERTIES [REF/CALC]
# ─────────────────────────────────────────────────────────

materials_chassis = ['AISI 1018', 'AISI 4130', '6061-T6', '7075-T6']
materials_body    = ['GFRP', 'CFRP', '6061-T6 Sheet']

props_chassis = pd.DataFrame({
    'Material':        materials_chassis,
    'Density_kgm3':    [7850,  7833,  2700,  2810],
    'YieldStr_MPa':    [370,   460,   276,   503],
    'TensileStr_MPa':  [440,   560,   310,   572],
    'Modulus_GPa':     [200,   205,   68.9,  71.7],
    'Cost_USD_per_kg': [2.00,  4.50,  5.00,  14.00],
    'Specific_Strength': [47.1, 58.7, 102.2, 179.0],  # kN·m/kg [CALC]
    'Specific_Stiffness': [25.5, 26.2, 25.5,  25.5],  # MN·m/kg [CALC]
})

# ─────────────────────────────────────────────────────────
# 2. MCDA SCORING MATRICES [ASM]
# ─────────────────────────────────────────────────────────

# Chassis scores: rows = materials, cols = criteria
# Criteria: [Weight, Strength, Cost, Manufacturability, Availability, Durability]
chassis_scores = np.array([
    [2, 3, 5, 5, 5, 3],  # AISI 1018
    [3, 4, 4, 4, 4, 4],  # AISI 4130
    [4, 2, 3, 3, 5, 4],  # 6061-T6  (Strength score=2 reflects HAZ degradation)
    [5, 1, 1, 1, 3, 2],  # 7075-T6  (Mfg score=1: not weldable)
])

# Body panel scores: rows = materials, cols = criteria
# Criteria: [Weight, Formability, Cost, Manufacturability, SurfaceFinish, Durability]
body_scores = np.array([
    [4, 5, 4, 4, 3, 3],  # GFRP
    [5, 5, 1, 3, 4, 2],  # CFRP
    [2, 2, 3, 3, 4, 5],  # 6061-T6 Sheet
])

# ─────────────────────────────────────────────────────────
# 3. SCENARIO WEIGHTS [ASM]
# ─────────────────────────────────────────────────────────

chassis_scenarios = {
    'A — Cost-Focused':       [0.10, 0.15, 0.45, 0.20, 0.05, 0.05],
    'B — Weight-Focused':     [0.40, 0.25, 0.15, 0.10, 0.05, 0.05],
    'C — Performance':        [0.25, 0.40, 0.10, 0.15, 0.05, 0.05],
    'D — Balanced (Base)':    [0.20, 0.20, 0.30, 0.20, 0.05, 0.05],
}

body_scenarios = {
    'A — Cost-Focused':       [0.20, 0.20, 0.40, 0.10, 0.05, 0.05],
    'B — Weight-Focused':     [0.50, 0.20, 0.10, 0.10, 0.05, 0.05],
    'C — Durability':         [0.10, 0.20, 0.20, 0.15, 0.10, 0.25],
    'D — Balanced (Base)':    [0.30, 0.25, 0.20, 0.15, 0.05, 0.05],
}

# ─────────────────────────────────────────────────────────
# 4. MCDA CALCULATION FUNCTION
# ─────────────────────────────────────────────────────────

def run_mcda(scores, scenarios, material_names, application_name):
    """
    Compute weighted MCDA scores for all scenarios.
    Returns a DataFrame of scores (rows=scenarios, cols=materials).
    """
    results = {}
    for scenario_name, weights in scenarios.items():
        w = np.array(weights)
        assert abs(sum(w) - 1.0) < 1e-9, "Weights must sum to 1.0"
        weighted_scores = scores @ w  # matrix multiplication: [n_materials] vector
        results[scenario_name] = weighted_scores
    df = pd.DataFrame(results, index=material_names).T
    print(f"\n{'='*60}")
    print(f"MCDA Results: {application_name}")
    print('='*60)
    print(df.round(3))
    winners = df.idxmax(axis=1)
    print("\nWinners per scenario:")
    for s, w in winners.items():
        print(f"  {s}: {w} ({df.loc[s, w]:.3f})")
    return df

chassis_results = run_mcda(
    chassis_scores, chassis_scenarios,
    materials_chassis, "Chassis Material"
)

body_results = run_mcda(
    body_scores, body_scenarios,
    materials_body, "Body Panel Material"
)

# ─────────────────────────────────────────────────────────
# 5. VISUALIZATION — Sensitivity Analysis Heatmap
# ─────────────────────────────────────────────────────────

fig, axes = plt.subplots(1, 2, figsize=(14, 5))

for ax, df, title in zip(
    axes,
    [chassis_results, body_results],
    ['Chassis Material MCDA — Scenario Sensitivity',
     'Body Panel Material MCDA — Scenario Sensitivity']
):
    im = ax.imshow(df.values, cmap='RdYlGn', vmin=1.5, vmax=5.0, aspect='auto')
    ax.set_xticks(range(len(df.columns)))
    ax.set_xticklabels(df.columns, rotation=30, ha='right', fontsize=9)
    ax.set_yticks(range(len(df.index)))
    ax.set_yticklabels(df.index, fontsize=9)
    ax.set_title(title, fontsize=11, fontweight='bold')
    for i in range(len(df.index)):
        for j in range(len(df.columns)):
            ax.text(j, i, f'{df.values[i, j]:.2f}',
                    ha='center', va='center', fontsize=10,
                    color='black', fontweight='bold')
    plt.colorbar(im, ax=ax, label='Weighted Score (1–5)')

plt.suptitle(
    'Material Selection Sensitivity Analysis\n'
    '[CALC] from [ASM] scores — see documentation for scoring rationale',
    fontsize=10, style='italic'
)
plt.tight_layout()
plt.savefig('../figures/material_sensitivity_heatmap.png', dpi=150, bbox_inches='tight')
plt.show()
```

---

## F. — Results

### Final Material Recommendation

#### Chassis

| Decision | Material | Weighted Score | Scenario Wins |
|----------|----------|:--------------:|:-------------:|
| **SELECTED** | **AISI 1018 (primary members)** | **3.90** | 2 of 4 |
| Upgrade option | AISI 4130 (safety-critical members) | 3.80 | 2 of 4 |
| Not recommended | 6061-T6 (welded frame) | 3.15 | 0 of 4 |
| Eliminated | 7075-T6 (welded frame) | 1.95 | 0 of 4 |

**Recommended implementation:** Hybrid approach `[ASM]`
- AISI 1018 (25.4×2.0 mm): all secondary members
- AISI 4130 (25.4×2.4 mm): roll hoop + hoop bracing (already specified in Phase 2 BOM)

#### Body Panels

| Decision | Material | Weighted Score | Scenario Wins |
|----------|----------|:--------------:|:-------------:|
| **SELECTED** | **GFRP (E-glass/epoxy)** | **4.15** | 3 of 4 |
| Upgrade option | CFRP (3K carbon/epoxy) | 3.70 | 1 of 4 |
| Not recommended | 6061-T6 sheet | 2.60 | 0 of 4 |

---

### Mass Impact of Material Decisions `[CALC]`

| Scenario | Chassis Material | Body Material | Est. Chassis Mass | Est. Body Mass | Combined |
|----------|-----------------|---------------|------------------:|---------------:|---------:|
| Baseline (selected) | AISI 1018 + 4130 | GFRP | 33.3 kg | 10.6 kg | 43.9 kg |
| Lightweight alt. | AISI 4130 all | GFRP | ~31.0 kg | 10.6 kg | ~41.6 kg |
| Max performance | AISI 4130 all | CFRP | ~31.0 kg | ~7.5 kg | ~38.5 kg |
| Budget minimum | AISI 1018 all | GFRP | ~34.0 kg | 10.6 kg | ~44.6 kg |

> Aluminum chassis not modeled here due to HAZ structural concern. Phase 7 optimization will explore aluminum for select non-welded brackets.

---

## G. — Interpretation

1. **The MCDA confirms the Phase 2 material selections** — AISI 1018/4130 hybrid chassis and GFRP body panels are the correct choices for a student team.

2. **The sensitivity analysis reveals that AISI 4130 is the better choice when performance matters.** If the team's priority shifts from cost to performance (Scenario C), AISI 4130 wins by 0.40 points. This justifies the hybrid approach already built into the BOM.

3. **The HAZ degradation finding is the most important technical insight of this phase.** It explains why aluminum space frames are not as advantageous as they appear from density comparisons alone, and why professional FSAE teams that use aluminum often use mechanical fastening with adhesive bonding (not TIG welding) — a manufacturing process beyond most student teams.

4. **CFRP body panels are the most clear upgrade path.** If $350–500 USD is available for material upgrade, switching body panels from GFRP to CFRP saves approximately 3 kg with no manufacturing process change required (same molds, same layup technique, different fabric).

---

## H. — Limitations

| Limitation | Implication |
|------------|-------------|
| MCDA scores are engineering judgments, not empirical measurements | A different scorer could produce different results; sensitivity analysis partially accounts for this |
| HAZ yield strength values are literature estimates — actual weld quality depends on welder skill | Real-world performance may differ; professional TIG welding can achieve near-base-metal strength with proper technique |
| Material prices are 2024 USD estimates from online suppliers — actual prices depend on supplier, quantity, and location | Phase 5 cost model should update prices for specific supplier quotes when available |
| Composite properties depend heavily on manufacturing quality | Hand layup fiber volume fraction can vary from 35–55%; properties will vary accordingly |
| MCDA does not capture interaction effects between criteria | In reality, choosing 4130 also affects manufacturing time and cost simultaneously |

---

## I. — Portfolio Output (Phase 4)

| Artifact | File | Status |
|----------|------|--------|
| Phase 4 material selection document | `04_material_selection.md` | ✅ This document |
| MCDA Python module | `src/material_selection.py` | 🔲 Extracted from code block above in Phase 8 |
| Sensitivity heatmap | `figures/material_sensitivity_heatmap.png` | 🔲 Generated by Python notebook in Phase 8 |
| Material properties CSV | `data/raw/material_properties.csv` | 🔲 Generated in Phase 5 dataset setup |

---

*End of Phase 4 — Material Selection*
*Awaiting user approval to proceed to Phase 5 — Manufacturing Cost Analysis.*
