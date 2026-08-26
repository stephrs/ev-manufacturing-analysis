# PHASE 3 — Manufacturing Process
## Data-Driven Manufacturing Analysis for an Electric Vehicle Prototype

> **Status:** Awaiting approval before proceeding to Phase 4.
> **Scope:** Steel space frame chassis + GFRP body panels (as defined in Phase 2).
> **Data Tags:** `[REF]` Reference | `[ASM]` Assumption | `[CALC]` Calculated | `[SYN]` Synthetic

---

## A. Engineering Objective

Phase 3 defines **how the vehicle is manufactured** — not just what it is made of.

A manufacturing plan that is vague (e.g., "weld tubes together") is not useful for cost estimation, bottleneck analysis, or optimization. This phase converts the Phase 2 BOM into a structured sequence of operations with:

- Defined inputs and outputs per step
- Identified machines and tools
- Time estimates
- Risk identification
- Quality checkpoints

This process model becomes the direct input to Phase 5 (Cost) and Phase 6 (Efficiency Analysis).

---

## B. Assumptions

| ID | Assumption | Classification | Basis |
|----|------------|----------------|-------|
| A-23 | All manufacturing performed in a university workshop | `[ASM]` | Phase 1 scope definition |
| A-24 | Two fabricators working independently on different components | `[ASM]` | Typical FSAE sub-team structure |
| A-25 | No CNC tube bending machine — manual/hydraulic tube bender used | `[ASM]` | University workshop constraint |
| A-26 | TIG welding used for all chassis steel joints | `[ASM]` | Superior weld quality vs MIG for thin-wall tube; standard FSAE practice |
| A-27 | GFRP layup is manual (hand layup with wet resin) | `[ASM]` | Most accessible composite process for student teams |
| A-28 | No autoclave curing — room-temperature cure epoxy system | `[ASM]` | No autoclave access assumed |
| A-29 | Welding jig built from steel tube + flat plate on a surface table | `[ASM]` | Standard FSAE jig approach |
| A-30 | Process times are estimated per operation — not measured from real build | `[ASM]` | No real build data available; estimates based on FSAE workshop guides and engineering judgment |
| A-31 | One fabricator can perform 8 productive hours/day in workshop | `[ASM]` | Standard working shift |
| A-32 | Setup time is counted separately from processing time | `[ASM]` | Essential for bottleneck analysis accuracy |
| A-33 | Inspection uses calipers, tape measure, angle gauges, and square | `[ASM]` | Basic university metrology equipment |
| A-34 | Primer + single coat paint applied after welding for corrosion protection | `[ASM]` | Minimum surface treatment for chassis |

---

## C. Data

| ID | Value | Unit | Source | Classification |
|----|-------|------|--------|----------------|
| R-11 | TIG welding travel speed (mild steel, 2 mm wall, skilled student) | 50–80 | mm/min | AWS D1.1 Structural Welding Code reference ranges; adapted to thin-wall tube | `[ASM]` |
| R-12 | TIG arc-on time as fraction of total welding time (efficiency factor) | 30–40% | % | General TIG welding productivity references; Lincoln Electric welding guides | `[ASM]` |
| R-13 | Typical tube notch time per joint (manual tube notcher) | 5–15 | min | FSAE workshop experience references | `[ASM]` |
| R-14 | GFRP hand layup rate (wetting + squeegee) | 0.5–1.0 | m²/hr | JEC Composites; general composites manufacturing references | `[ASM]` |
| R-15 | Room-temperature epoxy cure time (ambient 20–25°C) | 16–24 | hr | Typical laminating epoxy technical data sheets (West System, Entropy Resins) | `[ASM]` |
| R-16 | Minimum post-weld cooling time before repositioning chassis in jig | 15–30 | min | General welding thermal practice | `[ASM]` |

---

## 3.1 — Process Flow Overview

Two manufacturing streams run **partially in parallel**:

```
STREAM A — STEEL SPACE FRAME (CHASSIS)
=======================================

  [1] Material Procurement (Steel Tubes + Plate)
            ↓
  [2] Incoming Material Inspection
            ↓
  [3] Tube Layout & Measurement Marking
            ↓
  [4] Tube Cutting (Straight Cuts)
            ↓
  [5] Tube Bending (Curved Members: Roll Hoop, Front Hoop)
            ↓
  [6] Tube Notching / Coping (Joint Preparation)
            ↓
  [7] Welding Jig Fabrication & Setup
            ↓
  [8] Fit-up & Tack Welding (Dry Assembly)
            ↓
  [9] Dimensional Check — Pre-Weld
            ↓
  [10] Full TIG Welding
            ↓
  [11] Post-Weld Dimensional Inspection
            ↓
  [12] Weld Visual Inspection
            ↓
  [13] Weld Grinding & Dressing
            ↓
  [14] Plate Drilling & Machining (Brackets & Mounts)
            ↓
  [15] Bracket Fitting & Final Welding
            ↓
  [16] Surface Preparation (Sanding / Sandblasting)
            ↓
  [17] Primer & Paint Application
            ↓
  [18] Final Chassis Dimensional Inspection & Sign-Off
            ↓
  [CHASSIS COMPLETE → ASSEMBLY]


STREAM B — GFRP BODY PANELS
============================

  [19] Body Panel Design Finalization (Sketch + CAD Surface)
            ↓
  [20] Foam Plug Fabrication
            ↓
  [21] Plug Surface Finishing (Sanding → Body Filler → Primer)
            ↓
  [22] Mold Manufacturing (GFRP on Plug)
            ↓
  [23] Mold Finishing & Waxing
            ↓
  [24] Panel Layup (Resin + Glass Cloth)
            ↓
  [25] Curing (Room Temperature, 16–24 hr)
            ↓
  [26] Demolding
            ↓
  [27] Trimming & Drilling
            ↓
  [28] Panel Surface Finishing & Painting
            ↓
  [BODY PANELS COMPLETE → ASSEMBLY]


FINAL INTEGRATION
=================

  [Chassis + Body Panels]
            ↓
  [Body Panel Mounting & Alignment]
            ↓
  [Chassis–Body Integration Inspection]
            ↓
  [Hand-off to Powertrain / Electrical Subsystems]
```

---

## 3.2 — Detailed Process Stage Analysis

### STREAM A — CHASSIS

---

#### Stage 1 — Material Procurement

| Attribute | Detail |
|-----------|--------|
| **Purpose** | Acquire all raw materials before fabrication begins |
| **Input** | Phase 2 BOM (tube sizes, quantities, plate specifications) |
| **Output** | Raw steel tubes, plate stock, consumables delivered to workshop |
| **Tool / Resource** | Purchase order; online steel supplier (e.g., OnlineMetals, Metal Supermarkets) |
| **Operator** | Team purchasing lead |
| **Est. Processing Time** | 0.5 hr (order placement) + 3–7 days lead time `[ASM]` |
| **Setup Time** | Nil |
| **Major Risks** | Wrong material ordered; supplier stock-out; delayed delivery |
| **QC Checkpoint** | Verify mill certificates or material test reports (MTR) for AISI 4130 roll hoop tube `[ASM]` |
| **Possible Defects** | Wrong alloy delivered; incorrect OD/wall; poor surface condition |
| **Safety** | Standard material handling; no cutting/welding hazard at this stage |

---

#### Stage 2 — Incoming Material Inspection

| Attribute | Detail |
|-----------|--------|
| **Purpose** | Verify that all delivered materials match the BOM specification before fabrication begins |
| **Input** | Delivered raw tubes and plate stock |
| **Output** | Verified and tagged material ready for fabrication |
| **Tool** | Vernier calipers (±0.02 mm resolution), tape measure, visual inspection, material certificates |
| **Operator** | 1 fabricator |
| **Est. Processing Time** | 0.5 hr `[ASM]` |
| **Setup Time** | 0.1 hr |
| **Major Risks** | Non-conforming material accepted into production |
| **QC Checkpoint** | Measure OD and wall thickness of at least 3 samples per tube type; verify surface condition |
| **Possible Defects** | Dimensional out-of-spec; wrong alloy; rust/corrosion on surface |
| **Safety** | Gloves for handling sharp tube ends |

---

#### Stage 3 — Tube Layout & Measurement Marking

| Attribute | Detail |
|-----------|--------|
| **Purpose** | Transfer BOM cut-lengths onto raw tubes using a steel rule and marking fluid |
| **Input** | Verified raw tubes; Phase 2 BOM dimensions; CAD drawing (if available) |
| **Output** | Tubes marked with cut lines; cut-list reconciled to material stock |
| **Tool** | Steel rule (1 m), scriber/marker, V-block, combination square |
| **Operator** | 1 fabricator |
| **Est. Processing Time** | 1.0 hr `[ASM]` |
| **Setup Time** | 0.2 hr |
| **Major Risks** | Measurement error propagates to all downstream cuts |
| **QC Checkpoint** | Independent second check of all cut-lengths before cutting |
| **Possible Defects** | Incorrect length marking; illegible marks |
| **Safety** | Nil (marking only) |

---

#### Stage 4 — Tube Cutting (Straight Cuts)

| Attribute | Detail |
|-----------|--------|
| **Purpose** | Cut steel tubes to the lengths defined in the BOM |
| **Input** | Marked tubes |
| **Output** | Cut tubes of correct length with square ends |
| **Tool** | Cold saw (preferred) or angle grinder with thin cutting disc |
| **Operator** | 1 fabricator |
| **Est. Processing Time** | 3.5 hr (for all 20 chassis tube components; approx. 8 min/cut avg. including repositioning) `[ASM]` |
| **Setup Time** | 0.5 hr (saw setup, vice alignment) |
| **Major Risks** | Non-square cut ends (causes gap at weld joint); burrs; overheating thin wall |
| **QC Checkpoint** | Measure cut length (±0.5 mm); check squareness with engineer's square |
| **Possible Defects** | Under/over length; angled cut; excessive burr |
| **Safety** | PPE: face shield, gloves, hearing protection. Secure tube in vice before cutting. No loose clothing. |
| **Note** | Cold saw preferred over angle grinder for accuracy and repeatability. Angle grinder is faster but less square. `[ASM]` |

---

#### Stage 5 — Tube Bending

| Attribute | Detail |
|-----------|--------|
| **Purpose** | Produce curved tube members: main roll hoop (single-plane bend), front hoop (single-plane bend) |
| **Input** | Cut straight tubes (C-04, C-06) |
| **Output** | Bent tubes matching design geometry |
| **Tool** | Hydraulic tube bender with mandrel (25.4 mm die set) |
| **Operator** | 1 experienced fabricator (critical operation) |
| **Est. Processing Time** | 3.0 hr (including trial bends, setup, and adjustment) `[ASM]` |
| **Setup Time** | 1.0 hr (die selection, bender setup, trial piece) |
| **Major Risks** | Wrinkle/collapse on inner radius; springback (overbend required); incorrect bend angle; wall thinning |
| **QC Checkpoint** | Verify bend radius and angle against template (cardboard or MDF template from CAD drawing); check for wrinkling |
| **Possible Defects** | Tube wall collapse; wrinkles on inner bend; springback causing angle error; wall thinning at bend |
| **Safety** | Hydraulic system pressure: follow machine SOP. Secure tube before applying load. Eye protection. |
| **Note** | For 4130 chromoly (roll hoop), springback is higher than mild steel — expect to overbend by 2–5° `[ASM]`. A trial bend on scrap material is mandatory before bending the actual roll hoop. |

---

#### Stage 6 — Tube Notching / Coping (Joint Preparation)

| Attribute | Detail |
|-----------|--------|
| **Purpose** | Create saddle-shaped (cope) cuts at tube ends so they fit tightly against the outer surface of the receiving tube, enabling a full-penetration weld with minimal gap |
| **Input** | Cut and bent tubes |
| **Output** | Coped tube ends ready for fit-up |
| **Tool** | Tube notcher (hole saw type, 25.4 mm saddle notcher) or angle grinder with careful grinding |
| **Operator** | 1 fabricator (skill-dependent) |
| **Est. Processing Time** | 5.5 hr (approx. 8–12 min per joint; estimated 35 joints total across chassis) `[ASM]` |
| **Setup Time** | 0.5 hr |
| **Major Risks** | Poor fit (gap > 1 mm at joint increases weld difficulty and reduces joint strength); incorrect angle |
| **QC Checkpoint** | Dry-fit every coped joint to receiving tube; maximum acceptable gap: 1.5 mm (FSAE-E structural recommendation) `[ASM]` |
| **Possible Defects** | Excessive gap; incorrect cope angle; over-removed material (tube too short after coping) |
| **Safety** | Secure tube in notcher vice; sharp hole-saw edges; wear gloves |
| **Note** | This is one of the most time-consuming and skill-dependent stages. Poor notching is a primary cause of weld defects in student builds. |

---

#### Stage 7 — Welding Jig Fabrication & Setup

| Attribute | Detail |
|-----------|--------|
| **Purpose** | Build a steel fixture that holds all chassis tubes in their correct 3D positions while welding, preventing distortion |
| **Input** | Surface plate or flat table; steel square stock; clamps; chassis CAD drawing or dimensioned sketch |
| **Output** | A rigid, dimensionally accurate welding jig |
| **Tool** | Welder (MIG for jig construction speed); steel square stock; clamps; angle grinder |
| **Operator** | 1–2 fabricators |
| **Est. Processing Time** | 6.0 hr (jig design + fabrication + verification) `[ASM]` |
| **Setup Time** | 1.0 hr |
| **Major Risks** | Inaccurate jig produces a twisted or dimensionally incorrect chassis; jig collapse during welding |
| **QC Checkpoint** | Measure jig reference dimensions against chassis drawing; check squareness in 3 planes |
| **Possible Defects** | Jig twist; incorrect datum position; jig deflects under welding distortion |
| **Safety** | Same as welding; surface table sharp edges |
| **Note** | The welding jig is the most important process enabler. A poor jig produces an uncorrectable chassis. This stage is high-risk and time-intensive but not optional. `[ASM]` |

---

#### Stage 8 — Fit-up & Tack Welding

| Attribute | Detail |
|-----------|--------|
| **Purpose** | Assemble all tubes in the jig in the correct sequence and apply small tack welds to hold geometry before full welding |
| **Input** | Coped and bent tubes; welding jig |
| **Output** | Tacked chassis frame (rigid enough to remove from jig for full welding) |
| **Tool** | TIG welder (DCEN polarity, 2% ceriated tungsten, ER70S-2 filler for mild steel); clamps |
| **Operator** | 1 certified TIG welder |
| **Est. Processing Time** | 4.0 hr `[ASM]` |
| **Setup Time** | 0.5 hr (welder setup, gas check, tungsten grind) |
| **Major Risks** | Tacks crack during full weld heat cycle; premature removal from jig before adequate tacks |
| **QC Checkpoint** | Tacks at minimum 4 positions per joint; minimum tack size 5 mm; no cracks visible |
| **Possible Defects** | Tack crack; misaligned joint; insufficient tacks |
| **Safety** | TIG welding: UV radiation → shade 10+ lens. Inert gas (argon): no confined spaces. Ventilation required. Heat → burn risk. |

---

#### Stage 9 — Dimensional Check (Pre-Weld)

| Attribute | Detail |
|-----------|--------|
| **Purpose** | Verify chassis geometry is correct after tacking, before committing to full welding. Corrections at this stage are far easier than post-weld. |
| **Input** | Tacked chassis in jig |
| **Output** | Dimensional check report; go/no-go decision |
| **Tool** | Tape measure, calipers, digital angle gauge, plumb line or level |
| **Operator** | 1 inspector (second person, not the welder) |
| **Est. Processing Time** | 1.5 hr `[ASM]` |
| **Setup Time** | 0.2 hr |
| **Major Risks** | Errors not detected proceed to full weld; frame is then very difficult or impossible to correct |
| **QC Checkpoint** | Check: wheelbase (±2 mm), track width (±3 mm), roll hoop height (±2 mm), side impact tube positions, diagonals equal (frame square check) |
| **Possible Defects** | Frame twist; incorrect wheelbase; asymmetric suspension mounts |
| **Safety** | Nil (measurement only) |

---

#### Stage 10 — Full TIG Welding

| Attribute | Detail |
|-----------|--------|
| **Purpose** | Complete all structural welds on the chassis frame |
| **Input** | Tacked chassis |
| **Output** | Fully welded chassis frame |
| **Tool** | TIG welder; argon gas (99.999% pure); ER70S-2 filler (mild steel members); ER80S-D2 or ER70S-2 filler (4130 roll hoop joints) |
| **Operator** | 1 certified TIG welder; minimum 2 years TIG experience recommended |
| **Est. Processing Time** | 9.0 hr (estimated 35 joints; avg. 15 min/joint for full weld + cooling) `[ASM]` |
| **Setup Time** | 0.5 hr per session |
| **Major Risks** | Porosity; incomplete fusion; excessive distortion; heat cracking at 4130 joints; burn-through on thin wall |
| **QC Checkpoint** | Visual inspection after every 5 joints; no visible porosity, cracks, undercut, or incomplete fusion |
| **Possible Defects** | Porosity (argon coverage failure); undercut; cold lap (incomplete fusion); distortion; cracks |
| **Safety** | UV radiation: shade 12 auto-darkening helmet minimum. Argon: ventilation essential. Fume extraction recommended. Hot metal: no touching without gloves. |
| **Note** | 4130 chromoly joints require preheat (100–150°C) before welding to prevent hydrogen-induced cracking. `[ASM based on AWS D1.1 and Lincoln Electric 4130 welding guidance]` |

---

#### Stage 11 — Post-Weld Dimensional Inspection

| Attribute | Detail |
|-----------|--------|
| **Purpose** | Verify that welding distortion has not moved chassis geometry outside tolerance |
| **Input** | Fully welded chassis (cooled to ambient temperature) |
| **Output** | Post-weld dimensional report; pass/fail decision |
| **Tool** | Surface plate or flat table; tape measure; digital angle gauge; calipers |
| **Operator** | 1 inspector |
| **Est. Processing Time** | 1.5 hr `[ASM]` |
| **Setup Time** | 0.3 hr |
| **Major Risks** | Out-of-spec chassis cannot be corrected without cold/heat straightening (very risky on thin-wall tube) |
| **QC Checkpoint** | Re-check all Stage 9 dimensions. Acceptance criteria: wheelbase ±3 mm; roll hoop plumb ±2°; side impact height ±3 mm |
| **Possible Defects** | Chassis twist (diagonal measurement mismatch); wheelbase change from distortion |
| **Safety** | Nil |

---

#### Stage 12 — Weld Visual Inspection

| Attribute | Detail |
|-----------|--------|
| **Purpose** | Systematic visual check of all welds for surface defects per FSAE structural requirements |
| **Input** | Welded chassis (cooled) |
| **Output** | Weld inspection checklist (pass/rework/reject per joint) |
| **Tool** | Bright light; magnifying glass (×5); weld gauge; ruler |
| **Operator** | 1 inspector (preferably not the welder — independent check) |
| **Est. Processing Time** | 1.5 hr `[ASM]` |
| **Setup Time** | 0.2 hr |
| **Major Risks** | Defective weld passes inspection and enters service |
| **QC Checkpoint** | AWS D1.1 visual inspection criteria applied: check for undercut (<0.8 mm), overlap, porosity, cracks, incomplete fusion visible at weld face |
| **Possible Defects** | Porosity; undercut; cold lap; surface cracking |
| **Safety** | Nil |

---

#### Stage 13 — Weld Grinding & Dressing

| Attribute | Detail |
|-----------|--------|
| **Purpose** | Remove weld spatter, dress weld bead profile, smooth transitions for aesthetic and surface prep purposes |
| **Input** | Inspected welded chassis |
| **Output** | Chassis with dressed welds, ready for surface treatment |
| **Tool** | Angle grinder with flap disc (80-grit); die grinder for tight joints |
| **Operator** | 1 fabricator |
| **Est. Processing Time** | 2.0 hr `[ASM]` |
| **Setup Time** | 0.2 hr |
| **Major Risks** | Over-grinding reduces weld throat — structural failure risk. Grind only spatter and transition, not the weld body. |
| **QC Checkpoint** | Re-inspect any dressed weld for remaining defects; measure weld throat if possible |
| **Possible Defects** | Reduced weld throat from over-grinding; new surface marks |
| **Safety** | Face shield; gloves; hearing protection; sparks → fire hazard; remove flammables from area |

---

#### Stage 14 — Plate Drilling & Machining (Brackets)

| Attribute | Detail |
|-----------|--------|
| **Purpose** | Drill and finish all bracket plates (suspension mounts, motor mounts) for bolt-up hardware |
| **Input** | Cut plate blanks (from Stage 4 / separate plate cutting operation) |
| **Output** | Drilled and deburred bracket plates with correct hole patterns |
| **Tool** | Drill press; HSS drill bits; centre punch; deburring tool; files |
| **Operator** | 1 fabricator |
| **Est. Processing Time** | 2.5 hr (estimated 18 brackets × avg. 8 min each) `[ASM]` |
| **Setup Time** | 0.5 hr |
| **Major Risks** | Incorrect hole position (misaligns suspension geometry); drill wandering without centre punch |
| **QC Checkpoint** | Hole position checked with caliper from edge; hole diameter checked with drill gauge or go/no-go pin gauge |
| **Possible Defects** | Hole position error; hole diameter oversize; burrs remaining |
| **Safety** | Secure plate in vice before drilling; no gloves near rotating drill (entanglement risk); eye protection |

---

#### Stage 15 — Bracket Fitting & Final Welding

| Attribute | Detail |
|-----------|--------|
| **Purpose** | Weld all drilled brackets to chassis at correct positions and orientations |
| **Input** | Drilled brackets; welded chassis frame |
| **Output** | Chassis with all mounting hardware welded in place |
| **Tool** | TIG welder; clamps; square; alignment fixtures |
| **Operator** | 1 certified TIG welder |
| **Est. Processing Time** | 3.0 hr `[ASM]` |
| **Setup Time** | 0.5 hr |
| **Major Risks** | Suspension mount in wrong position or angle — propagates to suspension geometry error |
| **QC Checkpoint** | Position each bracket with a jig or dummy bolt before welding; verify with template |
| **Possible Defects** | Bracket misalignment; weld defects (as Stage 10) |
| **Safety** | As Stage 10 |

---

#### Stage 16 — Surface Preparation

| Attribute | Detail |
|-----------|--------|
| **Purpose** | Remove mill scale, rust, and contamination from steel surface before painting |
| **Input** | Finished welded chassis |
| **Output** | Clean, prepared steel surface ready for primer |
| **Tool** | Angle grinder with wire wheel; sandpaper (80–120 grit); clean cloth; acetone (degreasing) |
| **Operator** | 1 fabricator |
| **Est. Processing Time** | 2.5 hr `[ASM]` |
| **Setup Time** | 0.3 hr |
| **Major Risks** | Contaminated surface causes primer adhesion failure → rusting |
| **QC Checkpoint** | Surface free of visible contamination, grease, rust, and scale. Acetone wipe test (no residue on cloth). |
| **Possible Defects** | Remaining mill scale; grease contamination; rust formation if left too long before priming |
| **Safety** | Acetone: flammable solvent. No ignition sources. Ventilation required. PPE: gloves, eye protection. |

---

#### Stage 17 — Primer & Paint Application

| Attribute | Detail |
|-----------|--------|
| **Purpose** | Apply corrosion-protective primer and topcoat paint to chassis |
| **Input** | Surface-prepared chassis |
| **Output** | Primed and painted chassis |
| **Tool** | Spray gun or rattle can (aerosol); etch primer; 2K epoxy topcoat (or single-stage enamel) |
| **Operator** | 1 fabricator |
| **Est. Processing Time** | 3.5 hr (including flash-off time between coats) `[ASM]` |
| **Setup Time** | 0.5 hr (masking of mating surfaces / threaded inserts) |
| **Major Risks** | Paint overspray on weld inspection areas; runs and sags; insufficient film build |
| **QC Checkpoint** | Ensure all bare metal surfaces covered; no runs; cure according to product data sheet |
| **Possible Defects** | Paint runs; poor adhesion at unprimed spots; insufficient coverage |
| **Safety** | Solvent-based paint: fire and inhalation hazard. Spray booth or outdoor spraying required. Respirator with organic vapour cartridge. No ignition sources. |

---

#### Stage 18 — Final Chassis Dimensional Inspection & Sign-Off

| Attribute | Detail |
|-----------|--------|
| **Purpose** | Final verification of all critical chassis dimensions before integration with body and powertrain |
| **Input** | Painted and completed chassis |
| **Output** | Signed-off inspection report; chassis accepted for integration |
| **Tool** | Tape measure; digital angle gauge; calipers; plumb bob; suspension bolt-up check |
| **Operator** | 1 inspector + team lead sign-off |
| **Est. Processing Time** | 2.0 hr `[ASM]` |
| **Setup Time** | 0.5 hr |
| **Major Risks** | Undiscovered defect enters integrated vehicle |
| **QC Checkpoint** | Full re-measurement of all critical dimensions per acceptance criteria. All suspension brackets accept bolt hardware. Roll hoop geometry verified. |
| **Possible Defects** | Late discovery of dimensional error; paint damage to inspection surfaces |
| **Safety** | Nil |

---

### STREAM B — GFRP BODY PANELS

---

#### Stage 19 — Body Panel Design Finalization

| Attribute | Detail |
|-----------|--------|
| **Purpose** | Finalize the shape, attachment points, and layup schedule for each body panel before mold/plug work begins |
| **Input** | Phase 2 architecture; chassis model; aerodynamic concept |
| **Output** | Dimensioned sketches or CAD surface models per panel; layup schedule document |
| **Tool** | CAD (Fusion 360 surface modelling); paper sketches; reference vehicle photos |
| **Operator** | 1 designer/engineer |
| **Est. Processing Time** | 6.0 hr (all 6 panels; ~1 hr each average) `[ASM]` |
| **Setup Time** | 0.5 hr |
| **Major Risks** | Panel shape that doesn't fit chassis after mold is built — very costly mistake |
| **QC Checkpoint** | Cross-check panel dimensions against chassis envelope; verify clearance at all attachment points |
| **Possible Defects** | Panel interference with chassis tubes; attachment points in unreachable locations |
| **Safety** | Nil |

---

#### Stage 20 — Foam Plug Fabrication

| Attribute | Detail |
|-----------|--------|
| **Purpose** | Build the male plug (model of the panel outer surface) from foam, which will later be used to produce the female mold |
| **Input** | Finalized panel design dimensions; EPS or polyurethane foam blocks; MDF base board |
| **Output** | Rough foam plug of correct geometry |
| **Tool** | Hot wire cutter; rasps; coarse sandpaper (40–60 grit); bandsaw (if available) |
| **Operator** | 1–2 fabricators |
| **Est. Processing Time** | 16.0 hr total for all 6 panels (avg. 2.5 hr per panel rough shaping) `[ASM]` |
| **Setup Time** | 1.0 hr total |
| **Major Risks** | Plug shape does not match design; foam crumbles under sanding pressure; hot wire burns into wrong areas |
| **QC Checkpoint** | Compare plug profile to cardboard template at multiple cross-sections |
| **Possible Defects** | Incorrect profile; foam damage; asymmetry |
| **Safety** | Hot wire: burn risk; EPS foam vapours from cutting — ventilate. Do not cut PVC foam with hot wire (toxic). |

---

#### Stage 21 — Plug Surface Finishing

| Attribute | Detail |
|-----------|--------|
| **Purpose** | Achieve a smooth, accurate, sealable plug surface so the mold produces a good-quality panel |
| **Input** | Rough foam plug |
| **Output** | Smooth, primed foam plug ready for mold-making |
| **Tool** | Body filler (Bondo or polyester filler); sandpaper (80 → 120 → 220 → 400 grit); guide coat; surfacer primer |
| **Operator** | 1 fabricator |
| **Est. Processing Time** | 20.0 hr total for all 6 panels (avg. 3.0 hr per panel for filler + progressive sanding) `[ASM]` |
| **Setup Time** | 0.5 hr per panel |
| **Major Risks** | Insufficient surface finish produces a rough mold and rough panels. Every defect on the plug is replicated in the mold. |
| **QC Checkpoint** | Plug surface smooth to touch; no visible pinholes; guide coat reveals all remaining low spots |
| **Possible Defects** | Pinholes; waves (poor surface contour); filler cracking; primer fish-eye |
| **Safety** | Body filler: styrene content — ventilate. Sanding dust: respirator (P100). |

---

#### Stage 22 — Mold Manufacturing

| Attribute | Detail |
|-----------|--------|
| **Purpose** | Lay up a GFRP mold (female tool) on the finished plug surface. The mold is used repeatedly to produce the actual panels. |
| **Input** | Finished, primed, waxed plug; GFRP tooling fabric; tooling gel coat; epoxy or polyester laminating resin |
| **Output** | GFRP mold (female) for each panel |
| **Tool** | Mixing cups; disposable brushes; squeegees / rollers; peel ply; release wax (5–7 coats applied to plug) |
| **Operator** | 1–2 fabricators |
| **Est. Processing Time** | 18.0 hr total for all 6 molds (avg. 3.0 hr per mold layup) `[ASM]` |
| **Setup Time** | 1.5 hr per panel (waxing + gel coat application) |
| **Major Risks** | Mold bonding to plug (release agent failure → destroyed plug and mold); air bubbles in mold surface; mold distortion on demolding |
| **QC Checkpoint** | Verify release wax applied in minimum 5 coats + PVA release film. Gel coat uniform thickness (0.4–0.6 mm). No dry fabric in laminate. |
| **Possible Defects** | Mold bonded to plug; surface porosity; delamination in mold; incorrect contour |
| **Safety** | Resin: skin sensitizer; nitrile gloves mandatory. Styrene/epoxy vapours: ventilation + respirator. |

---

#### Stage 23 — Mold Finishing & Waxing

| Attribute | Detail |
|-----------|--------|
| **Purpose** | Polish the mold surface and apply release agent before panel layup |
| **Input** | Demolded GFRP mold |
| **Output** | Release-ready mold |
| **Tool** | Wet-and-dry paper (400–800 grit); polishing compound; release wax (minimum 5 coats) |
| **Operator** | 1 fabricator |
| **Est. Processing Time** | 6.0 hr total for all 6 molds (avg. 1.0 hr per mold) `[ASM]` |
| **Setup Time** | 0.3 hr |
| **Major Risks** | Insufficient release causes panel to bond to mold |
| **QC Checkpoint** | Wax coat count verified; mold surface checked for damage or contamination |
| **Possible Defects** | Insufficient release; scratched mold surface |
| **Safety** | Release wax compounds: ventilate |

---

#### Stage 24 — Panel Layup (Hand Layup)

| Attribute | Detail |
|-----------|--------|
| **Purpose** | Produce the actual GFRP body panels by wet hand layup in the molds |
| **Input** | Release-ready molds; E-glass woven fabric (plain weave 200–300 g/m²); epoxy laminating resin; hardener |
| **Output** | Wet-laid uncured GFRP panels in molds |
| **Tool** | Laminating brush; squeegee rollers; mixing cups (gravimetric scale for resin:hardener ratio); peel ply; plastic sheeting |
| **Operator** | 1–2 fabricators |
| **Est. Processing Time** | 12.0 hr total for all 6 panels (avg. 2.0 hr per panel; 2-layer layup at 0.5–1.0 m²/hr) `[ASM]` |
| **Setup Time** | 0.5 hr per panel |
| **Major Risks** | Incorrect resin:hardener ratio (panel never cures or cures incorrectly); dry spots (insufficient resin); trapped air |
| **QC Checkpoint** | Weigh resin and hardener gravimetrically (no volumetric mixing for structural panels). Verify resin saturation by back-lighting fabric. |
| **Possible Defects** | Dry spots (insufficient resin); resin-rich areas (excess resin, unnecessary weight); air entrapment; wrinkles in fabric |
| **Safety** | Epoxy: skin sensitizer; nitrile gloves; eye protection; no skin contact. Vapours: ventilation + half-face respirator with organic vapour cartridges. |

---

#### Stage 25 — Curing

| Attribute | Detail |
|-----------|--------|
| **Purpose** | Allow epoxy resin to cure to full mechanical properties |
| **Input** | Wet-laid panels in molds |
| **Output** | Cured GFRP panels |
| **Tool** | No machine required (room temperature cure); alternatively a curing oven or heat tent for faster cure |
| **Operator** | None during cure — monitoring only |
| **Est. Processing Time** | 16–24 hr cure time (ambient 20–25°C, West System or equivalent) `[ASM]` |
| **Setup Time** | 0.1 hr (cover molds to prevent contamination during cure) |
| **Major Risks** | Cure inhibition (contamination, low temperature); panel removed before adequate cure (green composite — insufficient strength) |
| **QC Checkpoint** | Tap-test mold (should not flex). Resin should be hard and non-tacky on peel ply before demolding. |
| **Possible Defects** | Incomplete cure; tacky surface; soft spots |
| **Safety** | Uncured epoxy in workspace — avoid skin contact until fully cured |

---

#### Stage 26 — Demolding

| Attribute | Detail |
|-----------|--------|
| **Purpose** | Remove cured panel from mold without damaging panel or mold |
| **Input** | Cured panels in molds |
| **Output** | Demolded GFRP panels (rough — untrimmed) |
| **Tool** | Wedge (plastic or wooden — NOT metal to avoid mold damage); rubber mallet; compressed air jet (for release assistance) |
| **Operator** | 1–2 fabricators |
| **Est. Processing Time** | 3.0 hr total for all 6 panels `[ASM]` |
| **Setup Time** | Nil |
| **Major Risks** | Panel or mold damaged during forced demolding; panel warps if removed too early |
| **QC Checkpoint** | Inspect panel and mold for damage immediately after demolding |
| **Possible Defects** | Panel edge damage; surface marks from wedge; warping |
| **Safety** | Sharp edges on cured GFRP — thick gloves; eye protection (dust from cracking) |

---

#### Stage 27 — Trimming & Drilling

| Attribute | Detail |
|-----------|--------|
| **Purpose** | Trim panel edges to design dimensions; drill attachment holes for chassis mounting |
| **Input** | Demolded rough panels |
| **Output** | Trimmed panels with correct outline and drilled mounting holes |
| **Tool** | Oscillating multitool or jigsaw with carbide blade; drill press; carbide-coated or diamond drill bits; template jig for hole positioning |
| **Operator** | 1 fabricator |
| **Est. Processing Time** | 7.0 hr total for all 6 panels (avg. 1.0 hr trim + 0.2 hr drilling per panel) `[ASM]` |
| **Setup Time** | 0.5 hr (template preparation) |
| **Major Risks** | Delamination at cut edges (incorrect blade); drill bit walking (no centre punch on composite); hole position error |
| **QC Checkpoint** | Edge delamination check (visual + tap test at edge); hole diameter check (go/no-go); trial fit to chassis |
| **Possible Defects** | Edge delamination; incorrect trimline; hole position error; hole oversize |
| **Safety** | GFRP cutting dust: extremely fine glass fibres — full-face respirator P100, long sleeves, gloves. Vacuum dust immediately. |

---

#### Stage 28 — Panel Surface Finishing & Painting

| Attribute | Detail |
|-----------|--------|
| **Purpose** | Apply surface finish and paint to body panels for aerodynamic smoothness and appearance |
| **Input** | Trimmed and drilled panels |
| **Output** | Finished and painted body panels ready for chassis mounting |
| **Tool** | Wet-and-dry paper (220 → 400 → 600 grit); guide coat; spray gun or rattle can; primer; topcoat |
| **Operator** | 1 fabricator |
| **Est. Processing Time** | 12.0 hr total for all 6 panels (avg. 2.0 hr per panel, including dry time between coats) `[ASM]` |
| **Setup Time** | 1.0 hr |
| **Major Risks** | Sanding too aggressively breaks through gel coat into laminate (cosmetic failure); paint adhesion failure |
| **QC Checkpoint** | Uniform colour; no visible pinholes; no paint runs |
| **Possible Defects** | Paint runs; sanding through surface; pinholes; fish-eye (contamination) |
| **Safety** | As Stage 17 (paint vapours); GFRP dust if sanding dry — use wet sanding only for surface work |

---

## 3.3 — Manufacturing Equipment Analysis

For every machine, the table below states whether it is **Used, Not Used, or Conditional** — and why.

| Equipment | Function | Decision | Justification |
|-----------|----------|----------|---------------|
| **Cold saw** | Accurate square tube cutting | ✅ USED | Best accuracy for tube cutting; essential for quality joints |
| **Angle grinder** | Cutting, grinding, surface prep | ✅ USED | Multi-purpose; used for weld dressing, surface prep, secondary cuts |
| **Hydraulic tube bender** | Bending roll hoop and front hoop | ✅ USED | Required for 3D curved members; mandrel type to prevent wall collapse |
| **Tube notcher (hole-saw type)** | Cope-cutting tube ends for joints | ✅ USED | Essential for clean saddle cuts; hand-filing is an alternative but much slower |
| **TIG welder** | All structural chassis welds | ✅ USED | Superior penetration and control for thin-wall tube vs MIG; FSAE structural requirement |
| **MIG welder** | Faster welding for non-structural items (jig) | ✅ USED (jig only) | Used only for jig fabrication where speed matters more than weld aesthetics |
| **Drill press** | Accurate bracket drilling | ✅ USED | More accurate than hand drill; safer for plate drilling |
| **Hand drill** | Miscellaneous holes; body panel drilling | ✅ USED | Portable; used for composite drilling with carbide bits |
| **Surface grinder** | High-tolerance flat surface machining | ❌ NOT USED | Bracket tolerances do not require surface grinding accuracy; adds cost and time unnecessarily |
| **Lathe** | Turning round components to precise dimensions | ⚠️ CONDITIONAL | Only needed if custom turned fittings (e.g., bearing carriers) are made in-house; default: use purchased hardware |
| **Milling machine** | Precision flat/slot machining | ⚠️ CONDITIONAL | May be needed for suspension upright brackets; assess case-by-case; simple brackets do not require milling |
| **Hot wire cutter** | EPS foam plug shaping | ✅ USED | Most efficient tool for foam plug fabrication |
| **Spray gun / HVLP** | Paint application | ✅ USED | Better finish than rattle can for larger surfaces; rattle can acceptable for prototype |
| **Vacuum pump (for infusion)** | Resin infusion or vacuum bagging | ❌ NOT USED (baseline) | Room-temperature wet layup selected as baseline; vacuum bagging improves fibre:resin ratio and is recommended as an upgrade in future work |

---

## 3.4 — Composite vs Metal Manufacturing Comparison

| Attribute | Steel Space Frame | GFRP Hand Layup |
|-----------|-------------------|-----------------|
| **Raw material** | AISI 1018/4130 tube | E-glass fabric + epoxy resin |
| **Primary process** | TIG welding | Hand layup + cure |
| **Key skill required** | TIG welding certification | Composite layup technique |
| **Tooling required** | Welding jig | Foam plug + GFRP mold |
| **Tooling lead time** | 1–2 days (weld jig) | 1–2 weeks (plug + mold cycle) |
| **Processing time** | Faster per component | Slower (cure wait time) |
| **Repeatability** | High (jig-controlled) | Moderate (hand layup variability) |
| **Material cost (chassis scale)** | Low (steel tube is cheap) | Moderate (fabric + resin + mold materials) |
| **Weight outcome** | Heavier (steel density 7,850 kg/m³) | Lighter (GFRP density ≈1,900 kg/m³) |
| **Structural modification** | Easy (weld-on extra brackets) | Difficult (drilling/bonding required) |
| **Repairability** | High (tack weld + re-grind) | Moderate (patch repair possible but visible) |
| **Surface finish (as-made)** | Requires grinding + paint | Can produce smooth gel-coat surface |
| **Tooling reuse** | High (jig reusable) | High (mold reusable for multiple parts) |
| **Health & Safety complexity** | UV welding radiation; hot metal | Chemical sensitizers (resin); fine glass dust |
| **Student skill accessibility** | Moderate (TIG welding is learnable) | Moderate (layup is learnable; discipline needed) |
| **Quality control** | Visual weld inspection; dimensional | Tap test; visual; weight check |

---

## 3.5 — Manufacturing Decision

### For the Chassis

> **Decision: Steel tube space frame with TIG welding.**

| Criterion | Steel Space Frame | Aluminum Space Frame | CFRP Monocoque |
|-----------|:-----------------:|:--------------------:|:--------------:|
| Student manufacturability | ✅ High | ⚠️ Moderate (TIG Al harder) | ❌ Low (autoclave or specialist tooling) |
| Cost | ✅ Low | ⚠️ Moderate | ❌ High |
| Available materials | ✅ Very wide | ✅ Wide | ⚠️ Limited (prepreg) |
| Workshop repairability | ✅ Easy | ⚠️ Moderate | ❌ Difficult |
| Weight | ⚠️ Moderate | ✅ Good | ✅ Excellent |
| Manufacturing time | ✅ Fast (vs monocoque) | ✅ Similar | ❌ Long (mold + cure cycles) |
| Structural adjustment | ✅ Easy (weld-on) | ⚠️ Possible | ❌ Very difficult |

**Verdict:** Steel space frame is the correct choice for a student team with a standard university workshop.
Aluminum is investigated as a Phase 4 material alternative (for mass reduction trade-off).
CFRP monocoque is noted as a future development path requiring significant additional capability.

### For the Body Panels

> **Decision: GFRP hand layup with room-temperature cure epoxy.**

| Criterion | GFRP Hand Layup | CFRP Hand Layup | Aluminum Sheet |
|-----------|:---------------:|:---------------:|:--------------:|
| Manufacturability (student) | ✅ High | ⚠️ Moderate | ✅ High |
| Material cost | ✅ Low | ❌ High | ⚠️ Moderate |
| Weight | ✅ Good | ✅ Very good | ⚠️ Moderate |
| Shape complexity | ✅ Excellent (molded) | ✅ Excellent | ⚠️ Limited (sheet forming) |
| Surface finish | ✅ Smooth (molded) | ✅ Smooth | ⚠️ Visible seams |
| Tooling required | ⚠️ Mold needed | ⚠️ Mold needed | ✅ Minimal |
| Repair | ⚠️ Patch repair | ⚠️ Patch repair | ✅ Easier |

**Verdict:** GFRP hand layup provides the best balance of shape freedom, weight, and cost for student body panels. CFRP panels are the natural upgrade path (Phase 4 will quantify the mass and cost difference).

---

## D. — Engineering Analysis

### Quality Checkpoint Register

| Stage | Checkpoint | Acceptance Criterion | Reject Action |
|-------|------------|---------------------|---------------|
| 2 | Incoming inspection | OD/wall within ±0.2 mm of spec | Return to supplier |
| 4 | Cut length | ±0.5 mm; square cut | Re-cut or discard |
| 5 | Bend angle | ±1° of design angle | Adjust (re-bend) or scrap |
| 6 | Cope fit | Gap ≤ 1.5 mm | Re-notch or file to fit |
| 9 | Pre-weld dimension | Wheelbase ±2 mm; roll hoop plumb ±2° | Adjust in jig before welding |
| 10 | Weld visual (during) | No visible porosity, cracks, undercut | Stop — rework defective weld |
| 11 | Post-weld dimension | Wheelbase ±3 mm | Straightening or reject |
| 12 | Weld visual (final) | Per AWS D1.1 visual criteria | Grind and re-weld defective area |
| 14 | Bracket holes | Position ±0.5 mm; diameter +0.1/-0.0 | Re-drill (oversize) or replace |
| 22 | Mold quality | Smooth, no delamination | Repair or re-make mold |
| 24 | Panel resin saturation | No dry spots; back-light check | Wet out dry areas before cure |
| 25 | Cure hardness | Hard, non-tacky | Extended cure time |
| 27 | Edge delamination | None at trimmed edges | Seal with resin; re-trim |

---

## E. — Data Science Analysis

### Process Time Summary Table (for Phase 6 Bottleneck Analysis)

All values are `[ASM]`. Setup time listed separately to enable value-added / non-value-added classification in Phase 6.

| Stage | Process Name | Stream | Processing Time (hr) | Setup Time (hr) | Inspection Time (hr) | Total Time (hr) |
|-------|-------------|--------|--------------------:|----------------:|---------------------:|----------------:|
| 1 | Material Procurement | Chassis | 0.5 | — | — | 0.5 + lead time |
| 2 | Incoming Inspection | Chassis | 0.5 | 0.1 | 0.5 | 1.1 |
| 3 | Layout & Marking | Chassis | 1.0 | 0.2 | 0.2 | 1.4 |
| 4 | Tube Cutting | Chassis | 3.5 | 0.5 | 0.5 | 4.5 |
| 5 | Tube Bending | Chassis | 3.0 | 1.0 | 0.5 | 4.5 |
| 6 | Tube Notching | Chassis | 5.5 | 0.5 | 1.0 | 7.0 |
| 7 | Jig Fabrication | Chassis | 6.0 | 1.0 | 0.5 | 7.5 |
| 8 | Tack Welding (Fit-up) | Chassis | 4.0 | 0.5 | 0.5 | 5.0 |
| 9 | Pre-Weld Dimension Check | Chassis | — | 0.2 | 1.5 | 1.7 |
| 10 | Full TIG Welding | Chassis | 9.0 | 0.5 | 0.5 | 10.0 |
| 11 | Post-Weld Dimension Check | Chassis | — | 0.3 | 1.5 | 1.8 |
| 12 | Weld Visual Inspection | Chassis | — | 0.2 | 1.5 | 1.7 |
| 13 | Weld Grinding & Dressing | Chassis | 2.0 | 0.2 | 0.5 | 2.7 |
| 14 | Bracket Drilling | Chassis | 2.5 | 0.5 | 0.5 | 3.5 |
| 15 | Bracket Welding | Chassis | 3.0 | 0.5 | 0.5 | 4.0 |
| 16 | Surface Preparation | Chassis | 2.5 | 0.3 | 0.3 | 3.1 |
| 17 | Primer & Paint | Chassis | 3.5 | 0.5 | 0.5 | 4.5 |
| 18 | Final Chassis Inspection | Chassis | — | 0.5 | 2.0 | 2.5 |
| **CHASSIS SUBTOTAL** | | | **46.5** | **7.5** | **11.5** | **65.5** |
| 19 | Panel Design Finalization | Body | 6.0 | 0.5 | 0.5 | 7.0 |
| 20 | Foam Plug Fabrication | Body | 16.0 | 1.0 | 1.0 | 18.0 |
| 21 | Plug Surface Finishing | Body | 20.0 | 0.5 | 1.0 | 21.5 |
| 22 | Mold Manufacturing | Body | 18.0 | 1.5 | 1.0 | 20.5 |
| 23 | Mold Finishing & Waxing | Body | 6.0 | 0.3 | 0.5 | 6.8 |
| 24 | Panel Layup | Body | 12.0 | 0.5 | 1.0 | 13.5 |
| 25 | Curing (elapsed time) | Body | — | 0.1 | 0.5 | 16–24 hr elapsed |
| 26 | Demolding | Body | 3.0 | — | 0.5 | 3.5 |
| 27 | Trimming & Drilling | Body | 7.0 | 0.5 | 1.0 | 8.5 |
| 28 | Surface Finishing & Paint | Body | 12.0 | 1.0 | 0.5 | 13.5 |
| **BODY SUBTOTAL** | | | **100.0** | **5.9** | **7.5** | **133.3** |
| **GRAND TOTAL** | | | **146.5** | **13.4** | **19.0** | **198.8** |

> **Important finding:** Body panel manufacturing (Stream B) requires approximately **twice the active labor hours** of chassis manufacturing (Stream A) — 100.0 hr vs 46.5 hr of processing time. This is a critical result for bottleneck analysis (Phase 6) and cost estimation (Phase 5).

> Cure time (Stage 25) adds 16–24 hours of **elapsed but non-labor time** per panel batch — this represents idle capacity for the composite stream.

### Critical Path Identification (Preview for Phase 6)

The **critical path** — the sequence of operations that determines minimum project duration — passes through:

```
Jig Fabrication (7.5 hr)
    → Tack Welding (5.0 hr)
    → Pre-Weld Check (1.7 hr)
    → Full TIG Welding (10.0 hr) ← LONGEST SINGLE CHASSIS OPERATION
    → Post-Weld Check (1.8 hr)
    → Bracket Operations (7.5 hr)
    → Surface Treatment + Paint (7.6 hr)
    → Final Inspection (2.5 hr)
Total critical chassis path ≈ 43.6 hr
```

For body panels, the longest single chain is:
```
Plug Finishing (21.5 hr)
    → Mold Manufacturing (20.5 hr)
    → Panel Layup + Cure (13.5 + 24 hr elapsed)
    → Finishing + Paint (13.5 hr)
Total critical body path ≈ 93.0 hr + cure elapsed time
```

**The body panel stream is on the critical path for total project completion.**

---

## F. — Results Summary

| Metric | Chassis Stream | Body Stream | Total |
|--------|--------------:|------------:|------:|
| Active processing time (hr) | 46.5 | 100.0 | 146.5 |
| Setup time (hr) | 7.5 | 5.9 | 13.4 |
| Inspection time (hr) | 11.5 | 7.5 | 19.0 |
| **Total active labor (hr)** | **65.5** | **113.4** | **178.9** |
| Non-labor elapsed time (hr) | — | ~96 (cure × 4 batches) | ~96 |
| Quality checkpoints | 13 | 8 | 21 |
| Number of process stages | 18 | 10 | 28 |
| Highest risk stage | Stage 7 (jig) | Stage 20 (plug fab) | — |
| Longest single stage (active) | Stage 10 — TIG welding (10.0 hr) | Stage 21 — Plug finishing (21.5 hr) | Stage 21 |

---

## G. — Interpretation

1. **Composite body panel manufacturing is the largest labor consumer.** 100 hr of processing vs 46.5 hr for the chassis. The plug fabrication and finishing stages alone (Stages 20–21) account for 39.5 hr — more than the entire chassis TIG welding operation.

2. **TIG welding jig setup (Stage 7) is the highest-risk single stage** on the chassis stream. An error here propagates through every downstream operation. This is where process planning attention and time budget should be concentrated.

3. **Cure elapsed time (Stage 25) does not consume labor but occupies the workspace** and prevents progress on mold-dependent operations. Scheduling cure overnight removes this constraint.

4. **21 quality checkpoints have been identified.** These will be categorized as value-added (inspection contributing to structural safety) and non-value-added (redundant checks) in Phase 6.

5. **The manufacturing time estimate (178.9 active labor hours)** significantly exceeds the Phase 2 BOM preliminary estimate of 61.6 hours. This is because Phase 3 adds all setup, inspection, jig work, surface finishing, and paint time that the Phase 2 BOM did not capture. The Phase 5 cost model will use the Phase 3 estimates, not the Phase 2 estimates.

---

## H. — Limitations

| Limitation | Implication |
|------------|-------------|
| All process times are engineering assumptions — not measured | Phase 7 sensitivity analysis will quantify cost impact of ±20% time variation |
| No process simulation performed | Critical path is approximated; full critical path requires network diagram (CPM) |
| Cure time assumes one batch of all 6 panels | Staggered cure batches would reduce elapsed time; labor time unchanged |
| Welding time does not account for welder fatigue | A real welder cannot maintain constant arc time; productivity will vary |
| Composite quality highly dependent on individual skill | Cannot be quantified without real layup quality data |

---

## I. — Portfolio Output (Phase 3)

| Artifact | File | Status |
|----------|------|--------|
| Phase 3 process document | `03_manufacturing_process.md` | ✅ This document |
| Process time table (CSV) | `data/raw/process_times.csv` | 🔲 Generated in Phase 5 setup |
| Quality checkpoint register | Embedded in this document | ✅ |
| Equipment justification table | Embedded in this document | ✅ |
| Process flow diagram | Embedded (text); to be replaced with Gantt chart or swimlane diagram in Python | ✅ Text version |

---

## Open Questions Before Phase 4

| # | Question | Default |
|---|----------|---------|
| Q-13 | Is the body panel mold-making included in the manufacturing time budget (i.e., is mold-making in scope)? | ✅ Yes — mold is a one-time cost amortized across the team's build life |
| Q-14 | Should vacuum bagging be included as an alternative composite process for Phase 4 comparison? | Recommend: Yes — as a quality improvement option |
| Q-15 | Is lathe/milling machine access assumed available (conditional use)? | ✅ Yes — for bracket machining if required |

---

*End of Phase 3 — Manufacturing Process*
*Awaiting user approval to proceed to Phase 4 — Material Selection.*
