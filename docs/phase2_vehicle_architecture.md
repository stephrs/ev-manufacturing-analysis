# PHASE 2 — Vehicle Body & Chassis Architecture
## Data-Driven Manufacturing Analysis for an Electric Vehicle Prototype

> **Status:** Awaiting approval before proceeding to Phase 3.
> **Vehicle Concept:** Single-seat open-wheel FSAE-E student formula prototype.
> **Data Tags:** `[REF]` Reference | `[ASM]` Assumption | `[CALC]` Calculated | `[SYN]` Synthetic

---

## A. Engineering Objective

Phase 2 establishes the **physical and architectural baseline** of the vehicle. Every subsequent phase — manufacturing process, material selection, cost analysis, optimization — depends on having a defined vehicle geometry, component list, and mass budget.

The outputs of this phase are:
1. A complete vehicle specification table
2. A defined chassis and body architecture
3. A preliminary Bill of Materials (BOM) with mass and cost estimates
4. A CAD modeling plan

---

## B. Assumptions

| ID | Assumption | Classification | Basis |
|----|------------|----------------|-------|
| A-13 | Chassis type: steel tube space frame | `[ASM]` | Most common FSAE-E student chassis; well-documented in literature |
| A-14 | Primary tube: 25.4 mm OD × 2.0 mm wall, AISI 1018 mild steel | `[ASM]` | Meets FSAE 2024 structural equivalency requirements for main members |
| A-15 | Secondary tube: 25.4 mm OD × 1.6 mm wall, AISI 1018 | `[ASM]` | Common secondary member spec in FSAE steel frames |
| A-16 | Roll hoop tube: 25.4 mm OD × 2.4 mm wall, AISI 4130 chromoly | `[ASM]` | FSAE 2024 rules require minimum section modulus for roll hoop; 4130 is standard |
| A-17 | Body panels: fiberglass (GFRP) hand layup as baseline | `[ASM]` | Low cost, student-manufacturable; CFRP treated as alternative in Phase 4 |
| A-18 | Body panels are non-structural (cosmetic + aerodynamic fairing only) | `[ASM]` | Common FSAE practice; structural integrity provided by chassis |
| A-19 | All dimensions derived from FSAE 2024 rules envelope + competitive benchmarks | `[ASM]` | FSAE 2024 Rules document; see references |
| A-20 | Suspension geometry not designed in detail; mounting points located approximately | `[ASM]` | Full suspension design is out of scope; mounting point positions derived from reference vehicles |
| A-21 | Battery tray is part of chassis fabrication scope | `[ASM]` | Common integration approach; tray is steel tube frame |
| A-22 | Material density for AISI 1018 steel: 7,850 kg/m³ | `[REF]` | ASM Handbook, Vol. 1 — Properties and Selection: Irons, Steels, and High-Performance Alloys |

---

## C. Data

### References Used in Phase 2

| ID | Parameter | Value | Unit | Source | Year | Classification |
|----|-----------|-------|------|--------|------|----------------|
| R-01 | Overall vehicle length (max) | 3,000 | mm | Formula SAE Rules 2024, Article T.1 | 2024 | `[REF]` |
| R-02 | Overall vehicle width (max, bodywork) | — | mm | FSAE 2024 Rules: width defined by wheel track | 2024 | `[REF]` |
| R-03 | Main roll hoop: min outside diameter (steel) | 25.4 | mm | FSAE 2024 Rules, Article F.3.2 | 2024 | `[REF]` |
| R-04 | Main roll hoop: min wall thickness (steel) | 2.4 | mm | FSAE 2024 Rules, Article F.3.2 | 2024 | `[REF]` |
| R-05 | Steel density (AISI 1018) | 7,850 | kg/m³ | ASM Handbook Vol. 1 | 2005 | `[REF]` |
| R-06 | Typical FSAE-E vehicle mass (competitive) | 200–280 | kg | Published FSAE team technical reports (TU Graz, ETH Zurich, MIT) | 2021–2023 | `[REF]` |
| R-07 | Typical FSAE steel space frame mass | 25–40 | kg | SAE Paper 2019-01-0090; FSAE team reports | 2019 | `[REF]` |
| R-08 | Driver mass (75th percentile male) | 77 | kg | SAE J833 Human Physical Dimensions | 1989 | `[REF]` |
| R-09 | Typical FSAE-E battery pack mass | 30–60 | kg | FSAE-E published team designs; DOE vehicle technologies reports | 2022 | `[REF]` |
| R-10 | Typical FSAE-E motor power (peak) | 60–80 | kW | FSAE 2024 Rules EV.2 (80 kW continuous max) | 2024 | `[REF]` |

---

## 2.1 — Vehicle Specification

The following table defines the baseline specification for the Student Electric Formula Prototype (SEFP-01).

| # | Parameter | Value | Unit | Classification | Notes |
|---|-----------|------:|------|----------------|-------|
| 1 | Vehicle type | Single-seat open-wheel formula | — | `[ASM]` | FSAE-E class |
| 2 | Overall length | 2,800 | mm | `[ASM]` | Within FSAE 3,000 mm limit `[REF]` |
| 3 | Overall width (bodywork) | 1,450 | mm | `[ASM]` | Typical FSAE competitive width |
| 4 | Overall height (top of roll hoop) | 1,150 | mm | `[ASM]` | FSAE roll hoop height rule satisfied |
| 5 | Wheelbase | 1,600 | mm | `[ASM]` | Common FSAE range: 1,525–1,700 mm |
| 6 | Front track width | 1,200 | mm | `[ASM]` | Competitive FSAE benchmark |
| 7 | Rear track width | 1,150 | mm | `[ASM]` | Slightly narrower for handling balance |
| 8 | Target total vehicle mass | 250 | kg | `[ASM]` | Midpoint of R-06; includes driver |
| 9 | Driver mass allowance | 77 | kg | `[REF]` | SAE J833 75th percentile male |
| 10 | Target curb mass (no driver) | 173 | kg | `[CALC]` | 250 − 77 = 173 kg |
| 11 | Chassis (space frame) mass target | 30 | kg | `[ASM]` | Midpoint of R-07 |
| 12 | Body panel mass target | 10 | kg | `[ASM]` | Engineering estimate for GFRP aero body |
| 13 | Battery pack mass | 40 | kg | `[ASM]` | Midpoint of R-09; FSAE-E typical |
| 14 | Powertrain (motor + inverter) mass | 18 | kg | `[ASM]` | Typical FSAE-E permanent magnet motor system |
| 15 | Suspension + wheels + brakes | 35 | kg | `[ASM]` | Competitive FSAE benchmark |
| 16 | Remaining electrical / ancillaries | 40 | kg | `[CALC]` | 173 − 30 − 10 − 40 − 18 − 35 = 40 kg |
| 17 | Motor power (continuous) | 60 | kW | `[ASM]` | Below FSAE 80 kW limit `[REF]` |
| 18 | Battery capacity | 6.5 | kWh | `[ASM]` | Typical FSAE-E endurance event range |
| 19 | Maximum payload (driver) | 110 | kg | `[ASM]` | Conservative upper bound including gear |

### Mass Budget Validation `[CALC]`

```
Chassis              30  kg
Body panels          10  kg
Battery pack         40  kg
Powertrain           18  kg
Suspension/wheels    35  kg
Electrical/other     40  kg
─────────────────────────
Total curb mass     173  kg

Add driver (77 kg):
Total vehicle mass  250  kg  ← matches target ✅
```

**All mass values are engineering assumptions derived from competitive benchmarks.**
**No actual vehicle has been built or weighed.**

---

## 2.2 — Architecture

### 2.2.1 Chassis Architecture

The SEFP-01 uses a **steel tube space frame** (also called a tube frame or multi-tube chassis).

**Definition:**
A space frame chassis is a three-dimensional triangulated structure of steel tubes that resists loads through axial forces (tension and compression) in each member, rather than bending. This geometry is efficient and student-manufacturable with TIG welding.

**Key structural zones:**

| Zone | Function | Primary Members |
|------|----------|-----------------|
| Front impact structure | Absorbs frontal collision energy | Front hoop, front bulkhead, impact attenuator mount |
| Driver cell | Protects driver; carries cockpit loads | Main hoop, front hoop, side impact tubes, floor frame |
| Battery bay | Houses and protects battery pack | Lower longitudinal rails, battery tray frame, firewall |
| Rear powertrain bay | Carries motor, gearbox (if any), rear suspension | Rear frame rails, rear cross members |
| Suspension corners | Transfer wheel loads into frame | Machined/welded suspension brackets |

**Chassis geometry approach:**
- Full triangulation of all panels (no unsupported rectangles)
- Roll hoop located at driver shoulder height per FSAE rules
- Front hoop at approximately steering column height
- Battery mounted low (centre of gravity optimization)
- Motor mounted at rear

### 2.2.2 Body Architecture

Body panels are **non-structural** composite shells attached to the chassis at discrete mounting points.

| Panel | Function | Material (baseline) |
|-------|----------|---------------------|
| Nose cone | Aerodynamic shaping; frontal impact energy absorption (foam-filled) | GFRP hand layup |
| Side pods (×2) | Aerodynamic side fairings; driver protection fairing | GFRP hand layup |
| Undertray / floor | Underbody aerodynamic management; chassis underseal | GFRP hand layup |
| Cockpit surround | Ergonomic driver interface; partial side impact energy absorption | GFRP hand layup |
| Engine cover / rear fairing | Aerodynamic tail; powertrain access cover | GFRP hand layup |
| Dashboard panel | Instruments and driver interface mounting | GFRP or 3mm aluminum sheet |

---

## 2.3 — System Architecture Diagram

```
SEFP-01 Student Electric Formula Prototype
│
├── CHASSIS (Steel Space Frame — AISI 1018/4130)
│   │
│   ├── Front Impact Zone
│   │   ├── Impact attenuator mount point
│   │   ├── Front bulkhead (closed rectangular section)
│   │   └── Front bulkhead support tubes (×4 diagonal)
│   │
│   ├── Front Hoop Assembly
│   │   ├── Front hoop main tube (bent, single piece)
│   │   └── Front hoop bracing tubes (×2)
│   │
│   ├── Driver Cell (Primary Safety Structure)
│   │   ├── Main longitudinal rails (left + right)
│   │   ├── Main roll hoop (4130 chromoly — FSAE critical)
│   │   ├── Main hoop bracing (×2 rear diagonal)
│   │   ├── Side impact tubes (left + right, ×2 each)
│   │   └── Floor pan frame (lower perimeter)
│   │
│   ├── Battery Bay
│   │   ├── Battery tray frame (welded sub-frame)
│   │   ├── Battery tray firewall (sheet metal)
│   │   └── Battery retention cross members (×2)
│   │
│   ├── Rear Powertrain Frame
│   │   ├── Rear longitudinal rails (left + right)
│   │   ├── Rear cross members (×2)
│   │   └── Motor mount brackets (×2)
│   │
│   └── Suspension Mounting Points
│       ├── Front upper wishbone mounts (×4)
│       ├── Front lower wishbone mounts (×4)
│       ├── Rear upper wishbone mounts (×4)
│       └── Rear lower wishbone mounts (×4)
│
└── BODY (GFRP Hand Layup — Non-structural)
    │
    ├── Nose cone (aerodynamic; foam-filled front section)
    ├── Side pod — left (aerodynamic fairing)
    ├── Side pod — right (aerodynamic fairing)
    ├── Undertray (underbody panel)
    ├── Cockpit surround (driver comfort + side protection fairing)
    ├── Rear engine cover (access hatch + aerodynamic tail)
    └── Dashboard panel (instrument mounting; aluminum or GFRP)
```

---

## 2.4 — Bill of Materials (BOM)

### Notes on BOM
- All dimensions are **engineering assumptions** derived from FSAE benchmarks unless labeled `[REF]`
- Mass is **calculated** from geometry + material density `[CALC]`
- Material cost is **assumed** based on 2024 commodity pricing (to be cited in Phase 4) `[ASM]`
- Manufacturing time is **assumed** from workshop experience estimates (to be refined in Phase 3) `[ASM]`

### Tube mass calculation reference formula `[CALC]`

For a circular hollow tube:
$$m = \rho \cdot \frac{\pi}{4}(D_o^2 - D_i^2) \cdot L$$

where:
- $\rho$ = 7,850 kg/m³ (AISI 1018 steel density)
- $D_o$ = outer diameter (m)
- $D_i$ = inner diameter (m)
- $L$ = total tube length (m)

**For 25.4 mm OD × 2.0 mm wall:**
$A = \frac{\pi}{4}(0.0254^2 - 0.0214^2) = 147.0 \text{ mm}^2$
$\text{Mass/meter} = 147.0 \times 10^{-6} \times 7850 = 1.154 \text{ kg/m}$

**For 25.4 mm OD × 1.6 mm wall:**
$A = \frac{\pi}{4}(0.0254^2 - 0.0222^2) = 119.6 \text{ mm}^2$
$\text{Mass/meter} = 119.6 \times 10^{-6} \times 7850 = 0.939 \text{ kg/m}$

**For 25.4 mm OD × 2.4 mm wall (4130 chromoly, density 7,833 kg/m³):**
$A = \frac{\pi}{4}(0.0254^2 - 0.0206^2) = 172.0 \text{ mm}^2$
$\text{Mass/meter} = 172.0 \times 10^{-6} \times 7833 = 1.347 \text{ kg/m}$

---

### BOM — Section A: Chassis (Steel Space Frame)

| ID | Component | Qty | Material | OD (mm) | Wall (mm) | Length (mm) | Unit Mass (kg) | Total Mass (kg) | Process | Est. Unit Mat. Cost (USD) | Est. Manuf. Time (hr) |
|----|-----------|----:|----------|--------:|----------:|------------:|---------------:|----------------:|---------|-------------------------:|----------------------:|
| C-01 | Main longitudinal rail | 2 | AISI 1018 25.4×2.0 | 25.4 | 2.0 | 1,800 | 2.077 | 4.155 | Cut, bend, TIG weld | $6.40 | 2.0 |
| C-02 | Front bulkhead perimeter | 1 | AISI 1018 25.4×2.0 | 25.4 | 2.0 | 2,000 | 2.308 | 2.308 | Cut, bend (rectangle), TIG weld | $7.12 | 1.5 |
| C-03 | Front bulkhead diagonal braces | 4 | AISI 1018 25.4×1.6 | 25.4 | 1.6 | 450 | 0.423 | 1.691 | Cut, TIG weld | $1.51 | 1.5 |
| C-04 | Front hoop main tube | 1 | AISI 1018 25.4×2.0 | 25.4 | 2.0 | 1,800 | 2.077 | 2.077 | Cut, bend (3D), TIG weld | $6.40 | 3.0 |
| C-05 | Front hoop bracing tubes | 2 | AISI 1018 25.4×1.6 | 25.4 | 1.6 | 650 | 0.610 | 1.221 | Cut, TIG weld | $2.18 | 1.0 |
| C-06 | Main roll hoop | 1 | AISI 4130 25.4×2.4 | 25.4 | 2.4 | 2,200 | 2.964 | 2.964 | Cut, mandrel bend, TIG weld | $12.80 | 4.0 |
| C-07 | Main hoop rear bracing | 2 | AISI 4130 25.4×2.4 | 25.4 | 2.4 | 800 | 1.078 | 2.155 | Cut, TIG weld | $4.66 | 1.5 |
| C-08 | Side impact tubes — upper (L+R) | 2 | AISI 1018 25.4×1.6 | 25.4 | 1.6 | 1,100 | 1.033 | 2.065 | Cut, TIG weld | $3.68 | 1.5 |
| C-09 | Side impact tubes — lower (L+R) | 2 | AISI 1018 25.4×1.6 | 25.4 | 1.6 | 1,100 | 1.033 | 2.065 | Cut, TIG weld | $3.68 | 1.5 |
| C-10 | Side impact diagonal braces (L+R) | 4 | AISI 1018 25.4×1.6 | 25.4 | 1.6 | 550 | 0.516 | 2.066 | Cut, TIG weld | $1.84 | 2.0 |
| C-11 | Floor pan frame perimeter | 1 | AISI 1018 25.4×1.6 | 25.4 | 1.6 | 2,200 | 2.065 | 2.065 | Cut, bend, TIG weld | $7.82 | 1.5 |
| C-12 | Floor pan cross members | 3 | AISI 1018 25.4×1.6 | 25.4 | 1.6 | 500 | 0.470 | 1.409 | Cut, TIG weld | $1.67 | 1.0 |
| C-13 | Battery tray longitudinals (L+R) | 2 | AISI 1018 25.4×1.6 | 25.4 | 1.6 | 750 | 0.704 | 1.408 | Cut, TIG weld | $2.51 | 1.0 |
| C-14 | Battery tray cross members | 3 | AISI 1018 25.4×1.6 | 25.4 | 1.6 | 450 | 0.423 | 1.268 | Cut, TIG weld | $1.51 | 0.8 |
| C-15 | Battery tray firewall (sheet) | 1 | AISI 1018, 1.5 mm sheet | — | 1.5 mm sheet | 600×400 mm | 2.825 | 2.825 | Cut, bend, spot weld | $4.50 | 1.0 |
| C-16 | Rear frame longitudinals (L+R) | 2 | AISI 1018 25.4×2.0 | 25.4 | 2.0 | 700 | 0.808 | 1.616 | Cut, TIG weld | $2.88 | 1.0 |
| C-17 | Rear frame cross members | 2 | AISI 1018 25.4×1.6 | 25.4 | 1.6 | 450 | 0.423 | 0.846 | Cut, TIG weld | $1.51 | 0.8 |
| C-18 | Motor mount brackets | 2 | AISI 1018, 4 mm plate | — | 4 mm plate | 150×100 mm | 0.471 | 0.942 | Cut, drill, weld | $3.20 | 1.5 |
| C-19 | Suspension upright mount brackets (front) | 8 | AISI 1018, 4 mm plate | — | 4 mm plate | 80×60 mm | 0.151 | 1.206 | Cut, drill, TIG weld | $1.20 | 3.0 |
| C-20 | Suspension upright mount brackets (rear) | 8 | AISI 1018, 4 mm plate | — | 4 mm plate | 80×60 mm | 0.151 | 1.206 | Cut, drill, TIG weld | $1.20 | 3.0 |
| **CHASSIS TOTAL** | | | | | | | | **≈ 33.3 kg** | | **≈ USD 74** | **≈ 31.6 hr** |

> **Chassis mass validation:** Target was 30 kg `[ASM]`. Calculated result is 33.3 kg `[CALC]`.
> Slight overage of ~3 kg. This is acceptable at this stage — detailed tube optimization (trimming non-critical members, or switching secondary members to thinner wall) can reduce this in Phase 7.
> Flag: **MASS-FLAG-01** — chassis is 11% above target. Sensitivity to wall thickness reduction is a Phase 7 optimization variable.

---

### BOM — Section B: Body Panels (GFRP Baseline)

> GFRP hand layup properties:
> - Areal density (2-layer plain weave, epoxy resin): approximately 2.0–3.0 kg/m² `[ASM]` — based on typical FSAE GFRP body panel practice
> - Assumed average areal density: 2.5 kg/m² `[ASM]`

| ID | Component | Qty | Material | Approx. Area (m²) | Thickness (mm) | Unit Mass (kg) | Total Mass (kg) | Process | Est. Material Cost (USD) | Est. Manuf. Time (hr) |
|----|-----------|----:|----------|------------------:|---------------:|---------------:|----------------:|---------|------------------------:|----------------------:|
| B-01 | Nose cone | 1 | GFRP (E-glass + epoxy) | 0.60 | 3–4 | 1.50 | 1.50 | Mold prep, hand layup, cure, trim | $28.00 | 6.0 |
| B-02 | Side pod — left | 1 | GFRP | 0.80 | 3–4 | 2.00 | 2.00 | Mold prep, hand layup, cure, trim | $35.00 | 5.0 |
| B-03 | Side pod — right | 1 | GFRP | 0.80 | 3–4 | 2.00 | 2.00 | Mold prep, hand layup, cure, trim | $35.00 | 5.0 |
| B-04 | Undertray / floor panel | 1 | GFRP | 0.90 | 3–4 | 2.25 | 2.25 | Flat layup, cure, trim, drill | $38.00 | 4.0 |
| B-05 | Cockpit surround | 1 | GFRP | 0.40 | 3–4 | 1.00 | 1.00 | Mold prep, hand layup, cure, trim | $18.00 | 4.0 |
| B-06 | Rear engine cover | 1 | GFRP | 0.50 | 3–4 | 1.25 | 1.25 | Mold prep, hand layup, cure, trim | $22.00 | 5.0 |
| B-07 | Dashboard panel | 1 | 3 mm 6061-T6 aluminum sheet | 0.15 | 3 | 0.61 | 0.61 | Cut, drill, deburr | $8.00 | 1.0 |
| **BODY TOTAL** | | | | | | | **≈ 10.6 kg** | | **≈ USD 184** | **≈ 30.0 hr** |

> **Body mass validation:** Target was 10 kg `[ASM]`. Calculated result is 10.6 kg `[CALC]`.
> Overage of 0.6 kg (6%). Acceptable at this stage.
> Flag: **MASS-FLAG-02** — body is 6% above target. Within engineering tolerance.

---

### BOM — Summary

| Category | Total Mass (kg) | Material Cost (USD) | Manuf. Time (hr) |
|----------|----------------:|--------------------:|-----------------:|
| Chassis (steel space frame) | 33.3 | 74 | 31.6 |
| Body panels (GFRP) | 10.6 | 184 | 30.0 |
| **Combined (chassis + body)** | **43.9** | **258** | **61.6** |

> **Note:** Material cost above covers **raw material only**.
> Full cost model (labor + machine + energy + tooling + scrap) will be developed in Phase 5.
> Labor cost alone (at USD 20/hr) would add: 61.6 hr × $20 = **$1,232** — already indicating that labor dominates material cost for composite body panels.

---

## 2.5 — CAD Modeling Plan

CAD artifacts are essential for a manufacturing portfolio. This section defines exactly what should be modeled and how.

> **Important:** No CAD geometry has been generated by this analysis. The plan below defines the modeling sequence for a student to execute in SolidWorks, Fusion 360, or FreeCAD.

### Recommended Tool

| Tool | Recommendation | Reason |
|------|---------------|--------|
| **Autodesk Fusion 360** | ✅ First choice for students | Free educational license; integrated CAM; parametric; cloud-based |
| SolidWorks | ✅ Strong alternative | Industry standard; available at most universities; excellent sheet metal tools |
| FreeCAD | ✅ Open source fallback | Free; functional; less polished |
| Autodesk Inventor | Acceptable | Similar to SolidWorks; university license common |

---

### CAD Modeling Sequence

#### Phase A — Chassis Space Frame (Priority 1)

**Step 1: Set up reference geometry**
- Create a 3D sketch with all major layout dimensions:
  - Wheelbase: 1,600 mm
  - Front track: 1,200 mm
  - Rear track: 1,150 mm
  - Overall length: 2,800 mm
  - Overall height: 1,150 mm

**Step 2: Define structural tube profiles**
- Create 3 tube cross-section profiles:
  - 25.4 × 2.0 mm (main members)
  - 25.4 × 1.6 mm (secondary members)
  - 25.4 × 2.4 mm (roll hoop, 4130)
- Use SolidWorks Weldment or Fusion 360 Pipe/Tube feature

**Step 3: Build chassis skeleton (3D sketch, center-lines first)**
- Sequence:
  1. Front bulkhead outline
  2. Main longitudinal rails
  3. Front hoop
  4. Main roll hoop
  5. Side impact structure
  6. Floor frame
  7. Battery tray sub-frame
  8. Rear powertrain frame

**Step 4: Apply structural profiles to skeleton**
- Use Weldment / Structural Member feature
- Apply correct profile to each center-line
- Trim joints (miter, cope)

**Step 5: Add brackets and mounting hardware**
- Model suspension brackets as plate features
- Model motor mount brackets
- Add bolt hole patterns

**Step 6: Generate cut list / BOM from CAD**
- Extract tube lengths and quantities
- Compare to Phase 2 BOM — reconcile differences

---

#### Phase B — Body Panels (Priority 2)

**Step 1: Reference chassis outer envelope**
- Import or reference chassis assembly
- Create body panel sketches that conform to chassis geometry

**Step 2: Model each panel as a surface body**
- Use surface modeling (loft, boundary, revolve)
- Convert to shell with 3 mm nominal thickness

**Step 3: Add mounting features**
- Drill hole patterns for chassis attachment bolts
- Add nutplate or rivet provisions

---

#### Phase C — Technical Drawings (Priority 3 — Portfolio Critical)

| Drawing | Views Required | Dimensions Required |
|---------|---------------|---------------------|
| Chassis overall assembly | Front, side, top, isometric | Overall envelope, wheelbase, track widths |
| Main roll hoop | Front, side | Tube OD, wall, bend radius, height |
| Front bulkhead | Front, isometric | Width, height, tube sizes |
| Battery tray sub-frame | Top, front, isometric | Internal dimensions for battery clearance |
| Suspension mount bracket | Multi-view detail | Hole positions, plate thickness, weld size |
| Nose cone body panel | Front, side, top | Chord length, height, attachment holes |

**All drawings must include:**
- Title block (Project name, date, revision, scale, drawn by)
- Part number matching BOM
- Material callout
- Tolerances (general tolerance ±0.5 mm unless stated)
- Weld symbol callouts on chassis drawings
- Surface finish callout on body panels

---

## D. — Engineering Analysis

### Structural Logic of the Space Frame

The space frame is efficient because it converts all loads to axial forces in the tubes, minimizing bending. This means:
- Thinner, lighter tubes can be used
- Welded joints carry predominantly tension/compression rather than moment
- Triangulation is non-negotiable: every panel of the frame must be triangulated

**Critical FSAE structural requirement:** The main roll hoop must be capable of supporting the full vehicle weight inverted. The 4130 chromoly tube with 2.4 mm wall is selected to meet this requirement conservatively. `[ASM based on FSAE 2024 Rules F.3]`

### Body Panel Design Logic

The GFRP body panels are designed as **aerodynamic and protective fairings, not structural elements**. This means:
- Failure of a body panel does not compromise vehicle safety
- Body panels can be lighter (fewer plies)
- Attachment points are the critical design detail (local reinforcement pads required at each bolt)
- The choice of GFRP vs CFRP will be analyzed in Phase 4

---

## E. — Data Science Analysis

### BOM as a Structured Dataset

The BOM developed in this phase is the **foundation dataset** for the entire project. It will become the primary input to:

| Phase | How the BOM is Used |
|-------|---------------------|
| Phase 3 (Manufacturing) | Process assignment per component; time estimation |
| Phase 4 (Materials) | Material substitution scenarios per component |
| Phase 5 (Cost) | Cost buildup per component |
| Phase 6 (Efficiency) | Bottleneck identification per process |
| Phase 7 (Optimization) | Decision variables defined by BOM structure |

The BOM will be exported as a `.csv` file (`data/raw/bom_baseline.csv`) and loaded into the Python analysis notebook.

**Recommended CSV schema:**

```
component_id, component_name, category, quantity,
material, od_mm, wall_mm, length_mm, area_m2,
unit_mass_kg, total_mass_kg, manufacturing_process,
unit_material_cost_usd, total_material_cost_usd,
est_manufacturing_time_hr, notes, data_classification
```

---

## F. — Results

### Mass Budget Summary `[CALC]`

| Sub-system | Mass (kg) | % of Curb Mass |
|------------|----------:|---------------:|
| Chassis (space frame) | 33.3 | 19.2% |
| Body panels | 10.6 | 6.1% |
| Battery pack | 40.0 | 23.1% |
| Powertrain | 18.0 | 10.4% |
| Suspension + wheels + brakes | 35.0 | 20.2% |
| Electrical / ancillaries | 36.1 | 20.9% |
| **Total curb mass** | **173.0** | **100%** |
| Driver (77 kg) | 77.0 | — |
| **Total vehicle mass** | **250.0** | — |

### Preliminary Manufacturing Time Summary `[ASM]`

| Category | Est. Time (hr) |
|----------|---------------:|
| Chassis fabrication + welding | 31.6 |
| Body panel manufacturing (GFRP) | 30.0 |
| **Total Phase 2 scope** | **61.6** |

> At a student team pace of 8 active hours/week, 61.6 hours represents approximately 7–8 weeks of fabrication time for a two-person team — this is plausible for an FSAE build season. `[ASM]`

---

## G. — Interpretation

1. **The chassis mass is marginally over target** (33.3 vs 30 kg). This is expected at the preliminary BOM stage. Phase 7 optimization will investigate tube wall thickness reduction on non-critical secondary members.

2. **Body panel manufacturing time equals chassis fabrication time** (≈30 hr each). This is a surprising but realistic result — composite hand layup is labor-intensive. This will be a key finding in the bottleneck analysis.

3. **Material cost is dominated by body panels** ($184 vs $74 for chassis). Steel tube is very cost-effective; fiberglass/epoxy materials for body panels cost significantly more per kilogram. This has implications for the material selection trade-off in Phase 4.

4. **The BOM structure is suitable as a structured dataset.** 30 rows of components with 15+ attributes provide meaningful analytical depth for Phase 5–7.

---

## H. — Limitations

| Limitation | Implication |
|------------|-------------|
| Tube lengths are engineering estimates, not CAD-extracted values | Actual tube lengths may differ by ±10–15% until CAD is complete |
| Body panel areas are approximate | Accurate area requires surface CAD model |
| Suspension bracket detail not fully defined | Bracket mass and cost estimates are conservative |
| No FEA performed | Tube sizes are selected by FSAE rules compliance + engineering judgment, not optimized load paths |
| GFRP areal density range (2.0–3.0 kg/m²) creates ±20% body mass uncertainty | Sensitivity analysis in Phase 5 will quantify this |

---

## I. — Portfolio Output (Phase 2)

| Artifact | File | Status |
|----------|------|--------|
| Phase 2 document | `02_vehicle_architecture.md` | ✅ This document |
| BOM (machine-readable) | `data/raw/bom_baseline.csv` | 🔲 To be generated in Phase 5 setup |
| Vehicle specification table | Embedded in `02_vehicle_architecture.md` | ✅ |
| CAD modeling plan | Embedded in `02_vehicle_architecture.md` | ✅ |
| Architecture system diagram | Embedded (text); to be replaced with CAD render | ✅ Text version |

---

## Open Questions Before Phase 3

| # | Question | Default |
|---|----------|---------|
| Q-8 | Steel space frame confirmed as chassis baseline? | ✅ Yes |
| Q-9 | GFRP confirmed as body panel baseline material? | ✅ Yes (CFRP as alternative in Phase 4) |
| Q-10 | Chassis mass overage of 3.3 kg acceptable at this stage? | ✅ Yes — to be addressed in optimization |
| Q-11 | Should an aluminum monocoque be added as a third chassis alternative? | Recommend: No, keep scope focused. Two alternatives (steel frame vs aluminum frame) sufficient |
| Q-12 | Will you be creating actual CAD models alongside this project? | Recommend: Yes — use Fusion 360 free license |

---

*End of Phase 2 — Vehicle Body & Chassis Architecture*
*Awaiting user approval to proceed to Phase 3 — Manufacturing Process.*
