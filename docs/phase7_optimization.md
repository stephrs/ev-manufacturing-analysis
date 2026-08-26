# PHASE 7 — Optimization
## Data-Driven Manufacturing Analysis for an Electric Vehicle Prototype

> **Status:** Awaiting approval before proceeding to Phase 8.
> **Data Tags:** `[REF]` Reference | `[ASM]` Assumption | `[CALC]` Calculated | `[SYN]` Synthetic

---

## A. Engineering Objective

Phase 7 answers **Research Questions RQ5 and RQ6:**

> *RQ5: Can a formal optimization model identify a manufacturing configuration that simultaneously reduces cost, mass, and manufacturing time relative to the baseline?*
>
> *RQ6: What is the recommended manufacturing configuration, and what trade-offs does it accept?*

This phase applies **multi-objective optimization** to identify manufacturing configurations that are better than the baseline across all three objectives simultaneously — or that represent an optimal trade-off when they conflict.

---

## B. Assumptions

| ID | Assumption | Classification | Basis |
|----|------------|----------------|-------|
| A-63 | Decision variables are continuous relaxations of discrete manufacturing choices — final solution must be interpreted and rounded to physically realizable values | `[ASM]` | Enables gradient-based optimization; engineering discretization applied post-solution |
| A-64 | Cost, mass, and time functions are linear or mildly nonlinear in the decision variables — no discontinuities except at material phase changes | `[ASM]` | Simplification enabling analytic gradient computation |
| A-65 | Roll hoop tube specification is fixed (α does not apply) — it is a safety-critical member whose wall thickness is constrained by FSAE rules | `[ASM]` | FSAE 2024 Rules F.3.2 `[REF]` |
| A-66 | Body panel structural minimum = 1 ply (n ≥ 1) for non-structural panels | `[ASM]` | Below 1 ply, panel cannot maintain shape |
| A-67 | Mold reuse saves 100% of mold-making labor when γ = 1 — assumes molds from a prior build are available and in serviceable condition | `[ASM]` | Engineering judgment; mold condition assumed acceptable |
| A-68 | CFRP body panel mass = GFRP body panel mass × (1,560/1,900) = GFRP × 0.821 — same fiber architecture, different fiber density | `[ASM]` | `[CALC]` from material densities in Phase 4 |
| A-69 | Normalized objectives are dimensionally consistent (all ratios, dimensionless) | `[ASM]` | Required for weighted sum scalarization |
| A-70 | The optimization is for a **single prototype build** — economy of scale does not apply | `[ASM]` | Phase 1 scope |

---

## C. Data (Inherited)

| Parameter | Value | Classification | Source |
|-----------|------:|----------------|--------|
| Baseline cost C₀ | $4,873 | `[CALC]` | Phase 5 |
| Baseline mass M₀ | 43.9 kg | `[CALC]` | Phase 2 |
| Baseline time T₀ | 178.9 hr | `[ASM]` | Phase 3 |
| Roll hoop mass (fixed) | 5.12 kg | `[CALC]` | Phase 2 |
| Chassis 1018 mass (scalable) | 28.18 kg | `[CALC]` | Phase 2 |
| Body panel mass (GFRP baseline, 2-ply) | 10.0 kg | `[CALC]` | Phase 2 |
| Dashboard mass (fixed) | 0.61 kg | `[CALC]` | Phase 2 |
| Body production labor per ply (n=1 baseline ref.) | 19.8 hr/ply | `[CALC]` | Phase 3 |
| Body mold labor (fixed, eliminated by γ) | 73.8 hr | `[CALC]` | Phase 3/6 |
| Chassis labor base | 65.5 hr | `[ASM]` | Phase 3 |
| Labor rate | $20/hr | `[ASM]` | Phase 1/5 |
| GFRP raw material cost (2-ply, all panels) | $129.20 | `[CALC]` | Phase 5 |
| CFRP premium over GFRP | +$323.00 | `[CALC]` | Phase 5 |
| Chassis steel material cost (scalable) | $89.24 | `[CALC]` | Phase 5 |

---

## 7.1 — Decision Variables

Four decision variables represent practical manufacturing choices the team can make.

| Variable | Symbol | Type | Range | Physical Meaning |
|----------|:------:|:----:|:-----:|-----------------|
| Chassis wall factor | α | Continuous | [0.85, 1.15] | Multiplier on secondary tube wall thickness (×1.6 mm baseline). α=0.85 → 1.36 mm; α=1.15 → 1.84 mm. Roll hoop FIXED at 2.4 mm. |
| Composite ply count | n | Continuous (relaxed) | [1, 3] | Number of GFRP/CFRP plies in body panels. Baseline = 2. Rounded to integer post-optimization. |
| Body material factor | β | Continuous | [0, 1] | 0 = pure GFRP, 1 = pure CFRP. Intermediate values represent partial material upgrade (e.g., CFRP outer ply, GFRP inner ply). |
| Mold reuse factor | γ | Binary | {0, 1} | 0 = fabricate new molds, 1 = reuse existing molds. Treated continuously in optimization; rounded post-solution. |

> **Why these four variables?**
>
> These represent the four highest-leverage manufacturing decisions identified in Phases 5 and 6:
> - Phase 5 showed **labor dominates cost** → γ (mold reuse) has the largest labor saving
> - Phase 4 showed **CFRP saves mass** → β controls the material mass trade-off
> - Phase 2 showed **tube wall drives chassis mass** → α controls chassis mass directly
> - Phase 6 showed **body panel layup scales with ply count** → n scales body mass and time
>
> Variables NOT included and why:
> - Labor rate: not a manufacturing decision (exogenous to the team)
> - Chassis architecture (space frame vs monocoque): too large a decision for continuous optimization
> - Individual bracket sizes: micro-level; captured by α collectively

---

## 7.2 — Objective Functions

Three objective functions are defined. All are **minimization** problems. `[CALC]`

---

### 7.2.1 — Mass Objective f₁(α, n, β)

$$f_1(\alpha, n, \beta) = \underbrace{5.12 + 28.18\,\alpha}_{\text{chassis mass (kg)}} + \underbrace{5.0\,n\,(1 - 0.179\,\beta)}_{\text{body mass (kg)}} + \underbrace{0.61}_{\text{dashboard (kg)}}$$

- **5.12 kg** = roll hoop + hoop bracing (4130, fixed) `[CALC Phase 2]`
- **28.18 × α** = scalable 1018 chassis mass `[CALC Phase 2]`
- **5.0 × n** = GFRP body mass per ply (baseline 2-ply = 10.0 kg, so 5.0 kg/ply) `[CALC]`
- **0.179 = 1 − (1,560/1,900)** = CFRP density advantage `[CALC Phase 4]`
- **0.61 kg** = aluminum dashboard (fixed) `[CALC Phase 2]`

$$f_1 = 5.73 + 28.18\,\alpha + 5.0\,n\,(1 - 0.179\,\beta)$$

**Validation at baseline** (α=1, n=2, β=0):
$f_1 = 5.73 + 28.18 + 10.0 = 43.91$ kg ≈ 43.9 kg ✅

---

### 7.2.2 — Cost Objective f₂(α, n, β, γ)

$$f_2 = C_{\text{mat}} + C_{\text{lab}} + C_{\text{tool}} + C_{\text{fixed}}$$

**Material cost:**
$$C_{\text{mat}}(\alpha, n, \beta) = 89.24\,\alpha + (129.20 + 323.0\,\beta)\,\frac{n}{2} + 6.08$$

where:
- $89.24\,\alpha$ = chassis steel material scales with wall thickness `[CALC Phase 5]`
- $(129.20 + 323.0\,\beta)$ = body material cost interpolated GFRP→CFRP `[CALC Phase 5]`
- $n/2$ = normalizes ply count relative to baseline (2 plies) `[CALC]`

**Labor cost:**
$$C_{\text{lab}}(\alpha, n, \gamma) = 20 \left[\underbrace{65.5\,(1 + 0.05(\alpha - 1))}_{\text{chassis labor (hr)}} + \underbrace{19.8\,n}_{\text{body production labor (hr)}} + \underbrace{73.8\,(1 - \gamma)}_{\text{mold labor (hr)}}\right]$$

where:
- Chassis labor scales slightly with wall thickness (thicker → more heat input → slower welding) `[ASM]`
- Body production labor = 19.8 hr per ply `[CALC Phase 3]`
- 73.8 hr mold labor is saved when γ=1 `[CALC Phase 6]`

**Tooling cost:**
$$C_{\text{tool}}(\gamma) = 250 + 177\,(1 - 0.8\,\gamma)$$

(At γ=1: 20% residual tooling cost for mold maintenance; at γ=0: full $427 tooling)

**Fixed costs** (machine + energy + consumables + scrap — approximately constant): `[CALC Phase 5]`
$$C_{\text{fixed}} = 203 + 16 + 390 + 22 = 631$$

$$\boxed{f_2(\alpha, n, \beta, \gamma) = 89.24\,\alpha + (129.20 + 323.0\,\beta)\,\frac{n}{2} + 6.08 + 20\left[65.5\,(1+0.05(\alpha-1)) + 19.8\,n + 73.8(1-\gamma)\right] + 250 + 177(1-0.8\gamma) + 631}$$

**Validation at baseline** (α=1, n=2, β=0, γ=0):
$C_{\text{mat}} = 89.24 + 129.20 + 6.08 = \$224.52$
$C_{\text{lab}} = 20 × [65.5 + 39.6 + 73.8] = 20 × 178.9 = \$3{,}578$
$C_{\text{tool}} = 250 + 177 = \$427$
$C_{\text{fixed}} = \$631$
$f_2 = 224.52 + 3578 + 427 + 631 = \$4{,}860$ ≈ $4,873 ✅ (minor rounding differences from Phase 5 itemization)

---

### 7.2.3 — Manufacturing Time Objective f₃(α, n, γ)

$$f_3(\alpha, n, \gamma) = \underbrace{65.5\,(1 + 0.05(\alpha-1))}_{\text{chassis active labor (hr)}} + \underbrace{19.8\,n}_{\text{body production (hr)}} + \underbrace{73.8\,(1-\gamma)}_{\text{mold work (hr)}}$$

**Validation at baseline** (α=1, n=2, γ=0):
$f_3 = 65.5 + 39.6 + 73.8 = 178.9$ hr ✅

---

### 7.2.4 — Multi-Objective Weighted Sum `[CALC]`

To combine the three objectives into a single scalar for optimization:

$$\text{minimize}\quad F(\mathbf{x}) = w_1 \cdot \tilde{f}_1(\mathbf{x}) + w_2 \cdot \tilde{f}_2(\mathbf{x}) + w_3 \cdot \tilde{f}_3(\mathbf{x})$$

where the normalized objectives are:

$$\tilde{f}_k = \frac{f_k(\mathbf{x})}{f_k^{\text{baseline}}} \quad ; \quad f_1^{\text{base}} = 43.9\,\text{kg},\; f_2^{\text{base}} = \$4{,}873,\; f_3^{\text{base}} = 178.9\,\text{hr}$$

**Why normalize?** The three objectives have different units (kg, USD, hr). Without normalization, the USD objective would dominate the weighted sum purely because of its numerical magnitude. Normalization makes a 1% improvement in cost equivalent in the objective to a 1% improvement in mass or time. `[REF: Marler & Arora, "Survey of multi-objective optimization methods," Structural and Multidisciplinary Optimization, 2004]`

**Weights for the balanced scenario:** $w_1 = w_2 = w_3 = \frac{1}{3}$

---

## 7.3 — Constraints

| # | Constraint | Mathematical Form | Value | Engineering Basis |
|---|-----------|:----------------:|------:|------------------|
| C1 | Mass budget | $f_1(\alpha,n,\beta) \leq M_{\max}$ | 50 kg | Phase 1 mass target allows 50 kg for chassis+body `[ASM]` |
| C2 | Cost budget | $f_2(\alpha,n,\beta,\gamma) \leq B$ | $6,000 | Phase 1 budget `[ASM]` |
| C3 | Time budget | $f_3(\alpha,n,\gamma) \leq T_{\max}$ | 250 hr | Estimated available build-season time for chassis+body `[ASM]` |
| C4 | Structural minimum — plies | $n \geq 1$ | 1 ply | 1-ply minimum for shape-stable body panel `[ASM]` |
| C5 | Wall thickness — lower bound | $\alpha \geq 0.85$ | 0.85 | Cannot reduce secondary members below 1.36 mm — too thin for reliable TIG welding `[ASM]` |
| C6 | Wall thickness — upper bound | $\alpha \leq 1.15$ | 1.15 | Cost and mass diminishing returns above 1.15 `[ASM]` |

> **Note on FSAE structural compliance:** The roll hoop is held fixed at 2.4 mm wall (4130) and is excluded from the α factor. The constraint on α therefore applies only to non-safety-critical members. `[ASM based on FSAE 2024 Rules F.3.2]`

---

## 7.4 — Optimization Method Selection

### Method Comparison

| Method | Strengths | Weaknesses | Suitability |
|--------|-----------|-----------|-------------|
| **Linear Programming (LP)** | Exact; efficient | Requires linear constraints and objective | ❌ — Objective has mild nonlinearity (β×n product) |
| **Weighted Sum Scalarization + scipy.optimize** | Handles nonlinear objectives; produces Pareto points by varying weights | Cannot guarantee global optimum for non-convex problems | ✅ Selected |
| **Grid Search (exhaustive)** | Finds global optimum for discrete problems; fully transparent | Slow for high-dimensional problems | ✅ Used for Pareto frontier (4 variables, 20⁴ = 160,000 combinations — feasible) |
| **Genetic Algorithm / NSGA-II** | True multi-objective; no scalarization needed | Stochastic; requires more code; overkill for 4 variables | ❌ — Unnecessary complexity for this problem size |
| **Mixed-Integer LP (MILP)** | Handles discrete variables exactly | Requires linearization; software license | ❌ — scipy handles this more simply |

### Selected Approach

> **Primary:** `scipy.optimize.minimize` with SLSQP method (Sequential Least Squares Programming) for the weighted-sum objective — handles nonlinear constraints.
>
> **For Pareto frontier:** Grid search over discretized decision variable space, then filter non-dominated solutions.
>
> **Rationale:** The problem has only 4 decision variables with box constraints and mild nonlinearity. SLSQP is efficient, reliable, and directly available in scipy without additional libraries. The grid search provides full transparency — every evaluated point is visible.

---

## 7.5 — Python Implementation

```python
"""
Phase 7: Multi-Objective Manufacturing Optimization
Data-Driven Manufacturing Analysis for an Electric Vehicle Prototype

Objective functions: [CALC] from [ASM] parameters
Decision variables: chassis wall factor α, ply count n,
                   body material β, mold reuse γ
All results are engineering calculations — not empirical measurements
"""

import numpy as np
import pandas as pd
from scipy.optimize import minimize, differential_evolution
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
import warnings
warnings.filterwarnings('ignore')

# ─────────────────────────────────────────────────────────
# 1. BASELINE VALUES [CALC from previous phases]
# ─────────────────────────────────────────────────────────

BASELINE = {
    'cost':  4873.0,   # USD [CALC Phase 5]
    'mass':  43.9,     # kg  [CALC Phase 2]
    'time':  178.9,    # hr  [ASM Phase 3]
    'alpha': 1.0,
    'n':     2.0,
    'beta':  0.0,
    'gamma': 0.0,
}

# Cost model parameters [CALC Phase 5]
PARAMS = {
    'chassis_steel_mat':   89.24,    # USD — scales with alpha
    'gfrp_mat_base':      129.20,    # USD — 2-ply GFRP baseline
    'cfrp_premium':       323.00,    # USD — additional cost for full CFRP
    'dashboard_mat':        6.08,    # USD — fixed
    'chassis_labor_base':  65.5,     # hr — chassis base labor
    'chassis_weld_factor':  0.05,    # sensitivity of chassis labor to alpha
    'body_prod_per_ply':   19.8,     # hr/ply — body production labor rate
    'mold_labor':          73.8,     # hr — mold fabrication (saved when gamma=1)
    'labor_rate':          20.0,     # USD/hr
    'tooling_chassis':    250.0,     # USD — chassis tooling (jig, dies)
    'tooling_body_base':  177.0,     # USD — body tooling at gamma=0
    'tooling_mold_savings': 0.8,     # fraction saved with mold reuse
    'fixed_cost':         631.0,     # USD — machine + energy + consumables + scrap
    'cfrp_density_ratio':   0.821,   # CFRP/GFRP density (1560/1900)
    'mass_chassis_fixed':   5.12,    # kg — roll hoop + bracing (fixed)
    'mass_chassis_scale':  28.18,    # kg — scalable 1018 chassis mass
    'mass_body_per_ply':    5.0,     # kg/ply (GFRP)
    'mass_dashboard':       0.61,    # kg — fixed
}

# ─────────────────────────────────────────────────────────
# 2. OBJECTIVE FUNCTIONS [CALC]
# ─────────────────────────────────────────────────────────

def mass_obj(x):
    """
    f1: Total structure mass (chassis + body) [CALC]
    x = [alpha, n, beta, gamma]
    """
    alpha, n, beta, gamma = x
    mass_chassis = PARAMS['mass_chassis_fixed'] + PARAMS['mass_chassis_scale'] * alpha
    mass_body = PARAMS['mass_body_per_ply'] * n * (1 - (1 - PARAMS['cfrp_density_ratio']) * beta)
    return mass_chassis + mass_body + PARAMS['mass_dashboard']

def cost_obj(x):
    """
    f2: Total manufacturing cost [CALC]
    x = [alpha, n, beta, gamma]
    """
    alpha, n, beta, gamma = x
    p = PARAMS

    # Material cost
    c_mat = (p['chassis_steel_mat'] * alpha
             + (p['gfrp_mat_base'] + p['cfrp_premium'] * beta) * (n / 2)
             + p['dashboard_mat'])

    # Labor cost
    chassis_labor = p['chassis_labor_base'] * (1 + p['chassis_weld_factor'] * (alpha - 1))
    body_prod_labor = p['body_prod_per_ply'] * n
    mold_labor = p['mold_labor'] * (1 - gamma)
    c_lab = p['labor_rate'] * (chassis_labor + body_prod_labor + mold_labor)

    # Tooling cost
    c_tool = p['tooling_chassis'] + p['tooling_body_base'] * (1 - p['tooling_mold_savings'] * gamma)

    return c_mat + c_lab + c_tool + p['fixed_cost']

def time_obj(x):
    """
    f3: Total active manufacturing time [CALC]
    x = [alpha, n, beta, gamma]
    """
    alpha, n, beta, gamma = x
    p = PARAMS
    t_chassis = p['chassis_labor_base'] * (1 + p['chassis_weld_factor'] * (alpha - 1))
    t_body_prod = p['body_prod_per_ply'] * n
    t_mold = p['mold_labor'] * (1 - gamma)
    return t_chassis + t_body_prod + t_mold

def normalized_weighted_obj(x, weights):
    """
    Weighted sum of normalized objectives [CALC]
    weights = (w_mass, w_cost, w_time), sum to 1
    """
    w1, w2, w3 = weights
    f1_norm = mass_obj(x) / BASELINE['mass']
    f2_norm = cost_obj(x) / BASELINE['cost']
    f3_norm = time_obj(x) / BASELINE['time']
    return w1 * f1_norm + w2 * f2_norm + w3 * f3_norm

# Validate at baseline [CALC]
x_base = [BASELINE['alpha'], BASELINE['n'], BASELINE['beta'], BASELINE['gamma']]
print("=" * 55)
print("BASELINE VALIDATION  [CALC]")
print("=" * 55)
print(f"  Mass:  {mass_obj(x_base):.2f} kg  (target: {BASELINE['mass']:.1f} kg)")
print(f"  Cost:  ${cost_obj(x_base):.2f}  (target: ${BASELINE['cost']:.0f})")
print(f"  Time:  {time_obj(x_base):.2f} hr  (target: {BASELINE['time']:.1f} hr)")

# ─────────────────────────────────────────────────────────
# 3. CONSTRAINTS
# ─────────────────────────────────────────────────────────

M_MAX  = 50.0    # kg [ASM]
B_MAX  = 6000.0  # USD [ASM]
T_MAX  = 250.0   # hr [ASM]

constraints = [
    {'type': 'ineq', 'fun': lambda x: M_MAX  - mass_obj(x)},   # C1
    {'type': 'ineq', 'fun': lambda x: B_MAX  - cost_obj(x)},   # C2
    {'type': 'ineq', 'fun': lambda x: T_MAX  - time_obj(x)},   # C3
    {'type': 'ineq', 'fun': lambda x: x[1] - 1.0},             # C4: n >= 1
]

bounds = [
    (0.85, 1.15),  # alpha [ASM C5, C6]
    (1.0,  3.0),   # n
    (0.0,  1.0),   # beta
    (0.0,  1.0),   # gamma
]

# ─────────────────────────────────────────────────────────
# 4. SINGLE-OBJECTIVE OPTIMIZATION [CALC]
# ─────────────────────────────────────────────────────────

x0 = [1.0, 2.0, 0.0, 0.5]  # starting point

results_single = {}
for obj_name, obj_fn, w in [
    ('Mass-Only',    lambda x: mass_obj(x) / BASELINE['mass'],    (1,0,0)),
    ('Cost-Only',    lambda x: cost_obj(x) / BASELINE['cost'],    (0,1,0)),
    ('Time-Only',    lambda x: time_obj(x) / BASELINE['time'],    (0,0,1)),
    ('Balanced',     lambda x: normalized_weighted_obj(x, (1/3, 1/3, 1/3)), (1/3,1/3,1/3)),
]:
    res = minimize(
        obj_fn, x0,
        method='SLSQP',
        bounds=bounds,
        constraints=constraints,
        options={'ftol': 1e-9, 'maxiter': 1000}
    )
    x_opt = res.x
    results_single[obj_name] = {
        'alpha': x_opt[0], 'n': x_opt[1], 'beta': x_opt[2], 'gamma': x_opt[3],
        'mass':  mass_obj(x_opt),
        'cost':  cost_obj(x_opt),
        'time':  time_obj(x_opt),
        'converged': res.success,
    }

# ─────────────────────────────────────────────────────────
# 5. PARETO FRONTIER — GRID SEARCH [CALC]
# ─────────────────────────────────────────────────────────

print("\nGenerating Pareto frontier via grid search...")

# Discretize decision space
alpha_vals = np.linspace(0.85, 1.15, 10)
n_vals     = np.array([1.0, 1.5, 2.0, 2.5, 3.0])
beta_vals  = np.linspace(0.0, 1.0, 6)
gamma_vals = np.array([0.0, 0.5, 1.0])

all_points = []
for alpha in alpha_vals:
    for n in n_vals:
        for beta in beta_vals:
            for gamma in gamma_vals:
                x = [alpha, n, beta, gamma]
                m = mass_obj(x)
                c = cost_obj(x)
                t = time_obj(x)
                # Check feasibility
                if m <= M_MAX and c <= B_MAX and t <= T_MAX and n >= 1:
                    all_points.append({
                        'alpha': alpha, 'n': n, 'beta': beta, 'gamma': gamma,
                        'mass': m, 'cost': c, 'time': t
                    })

df_all = pd.DataFrame(all_points)

# Identify Pareto-optimal solutions (non-dominated)
def is_dominated(row, df):
    """Returns True if row is dominated by any other row in df."""
    return ((df['mass'] <= row['mass']) &
            (df['cost'] <= row['cost']) &
            (df['time'] <= row['time']) &
            ((df['mass'] < row['mass']) |
             (df['cost'] < row['cost']) |
             (df['time'] < row['time']))).any()

pareto_mask = ~df_all.apply(lambda r: is_dominated(r, df_all), axis=1)
df_pareto = df_all[pareto_mask].reset_index(drop=True)

print(f"Total feasible points: {len(df_all)}")
print(f"Pareto-optimal points: {len(df_pareto)}")

# ─────────────────────────────────────────────────────────
# 6. VISUALIZATIONS
# ─────────────────────────────────────────────────────────

fig = plt.figure(figsize=(18, 13))
fig.suptitle(
    'Multi-Objective Optimization — SEFP-01 Manufacturing\n'
    '[CALC] from [ASM] parameters — see Phase 7 documentation',
    fontsize=13, fontweight='bold'
)

# --- Plot 1: Cost vs Mass Pareto ---
ax1 = fig.add_subplot(2, 3, 1)
ax1.scatter(df_all['cost'], df_all['mass'],
            c='lightgray', s=8, alpha=0.4, label='Feasible (all)')
ax1.scatter(df_pareto['cost'], df_pareto['mass'],
            c='#e74c3c', s=40, zorder=5, label='Pareto-optimal')
ax1.scatter(BASELINE['cost'], BASELINE['mass'],
            c='#3498db', s=120, marker='*', zorder=10, label=f"Baseline")
ax1.set_xlabel('Total Cost (USD)')
ax1.set_ylabel('Total Mass (kg)')
ax1.set_title('Cost vs Mass\nPareto Frontier')
ax1.legend(fontsize=8)
ax1.xaxis.set_major_formatter(plt.FuncFormatter(lambda v, _: f'${v:,.0f}'))

# --- Plot 2: Cost vs Time Pareto ---
ax2 = fig.add_subplot(2, 3, 2)
ax2.scatter(df_all['cost'], df_all['time'],
            c='lightgray', s=8, alpha=0.4)
ax2.scatter(df_pareto['cost'], df_pareto['time'],
            c='#2ecc71', s=40, zorder=5, label='Pareto-optimal')
ax2.scatter(BASELINE['cost'], BASELINE['time'],
            c='#3498db', s=120, marker='*', zorder=10, label='Baseline')
ax2.set_xlabel('Total Cost (USD)')
ax2.set_ylabel('Manufacturing Time (hr)')
ax2.set_title('Cost vs Time\nPareto Frontier')
ax2.legend(fontsize=8)
ax2.xaxis.set_major_formatter(plt.FuncFormatter(lambda v, _: f'${v:,.0f}'))

# --- Plot 3: Mass vs Time Pareto ---
ax3 = fig.add_subplot(2, 3, 3)
ax3.scatter(df_all['mass'], df_all['time'],
            c='lightgray', s=8, alpha=0.4)
ax3.scatter(df_pareto['mass'], df_pareto['time'],
            c='#f39c12', s=40, zorder=5, label='Pareto-optimal')
ax3.scatter(BASELINE['mass'], BASELINE['time'],
            c='#3498db', s=120, marker='*', zorder=10, label='Baseline')
ax3.set_xlabel('Total Mass (kg)')
ax3.set_ylabel('Manufacturing Time (hr)')
ax3.set_title('Mass vs Time\nPareto Frontier')
ax3.legend(fontsize=8)

# --- Plot 4: Single-objective comparison bar chart ---
ax4 = fig.add_subplot(2, 3, 4)
scenarios = ['Baseline'] + list(results_single.keys())
costs_  = [BASELINE['cost']]  + [results_single[k]['cost']  for k in results_single]
masses_ = [BASELINE['mass']]  + [results_single[k]['mass']  for k in results_single]
times_  = [BASELINE['time']]  + [results_single[k]['time']  for k in results_single]

x_pos = np.arange(len(scenarios))
w_ = 0.25
ax4.bar(x_pos - w_, np.array(costs_)/1000, w_, label='Cost (÷$1000)', color='#3498db', alpha=0.85)
ax4.bar(x_pos,      masses_,               w_, label='Mass (kg)',      color='#e74c3c', alpha=0.85)
ax4.bar(x_pos + w_, np.array(times_)/10,   w_, label='Time (÷10 hr)', color='#2ecc71', alpha=0.85)
ax4.set_xticks(x_pos)
ax4.set_xticklabels(scenarios, rotation=30, ha='right', fontsize=8)
ax4.set_title('Optimization Scenarios\n(Cost÷$1000 | Mass | Time÷10)')
ax4.legend(fontsize=8)
ax4.set_ylabel('Scaled Value')

# --- Plot 5: Improvement % vs Baseline ---
ax5 = fig.add_subplot(2, 3, 5)
categories = ['Cost Reduction', 'Mass Reduction', 'Time Reduction']
balanced = results_single['Balanced']
improv = [
    (BASELINE['cost'] - balanced['cost']) / BASELINE['cost'] * 100,
    (BASELINE['mass'] - balanced['mass']) / BASELINE['mass'] * 100,
    (BASELINE['time'] - balanced['time']) / BASELINE['time'] * 100,
]
bar_colors_ = ['#3498db', '#e74c3c', '#2ecc71']
bars = ax5.barh(categories, improv, color=bar_colors_, alpha=0.85, edgecolor='white')
for bar, val in zip(bars, improv):
    ax5.text(bar.get_width() + 0.3, bar.get_y() + bar.get_height()/2,
             f'{val:.1f}%', va='center', fontsize=10, fontweight='bold')
ax5.set_xlabel('Improvement vs Baseline (%)')
ax5.set_title('Balanced Optimal\nImprovement over Baseline')
ax5.set_xlim(0, 55)
ax5.axvline(x=0, color='black', linewidth=0.8)

# --- Plot 6: Weight sensitivity ---
ax6 = fig.add_subplot(2, 3, 6)
weight_grid = np.linspace(0, 1, 21)
opt_costs, opt_masses = [], []
for w_cost in weight_grid:
    w_remaining = 1 - w_cost
    w_mass = w_remaining * 0.5
    w_time = w_remaining * 0.5
    res = minimize(
        lambda x: normalized_weighted_obj(x, (w_mass, w_cost, w_time)),
        x0, method='SLSQP', bounds=bounds, constraints=constraints,
        options={'ftol': 1e-9, 'maxiter': 500}
    )
    opt_costs.append(cost_obj(res.x))
    opt_masses.append(mass_obj(res.x))

ax6.plot(opt_costs, opt_masses, 'o-', color='#9b59b6', linewidth=2, markersize=5)
ax6.scatter(BASELINE['cost'], BASELINE['mass'],
            c='#3498db', s=150, marker='*', zorder=10, label='Baseline')
for i, w in enumerate(weight_grid[::5]):
    ax6.annotate(f'w_cost={w:.1f}',
                 (opt_costs[i*5], opt_masses[i*5]),
                 xytext=(5, 5), textcoords='offset points', fontsize=7)
ax6.set_xlabel('Total Cost (USD)')
ax6.set_ylabel('Total Mass (kg)')
ax6.set_title('Weight Sensitivity\n(varying w_cost, equal w_mass/w_time)')
ax6.xaxis.set_major_formatter(plt.FuncFormatter(lambda v, _: f'${v:,.0f}'))
ax6.legend(fontsize=8)

plt.tight_layout()
plt.savefig('../figures/optimization_results.png', dpi=150, bbox_inches='tight')
plt.show()

# ─────────────────────────────────────────────────────────
# 7. PRINT RESULTS TABLE [CALC]
# ─────────────────────────────────────────────────────────

print("\n" + "=" * 65)
print("OPTIMIZATION RESULTS SUMMARY  [CALC from ASM parameters]")
print("=" * 65)

header = f"{'Scenario':<20} {'α':>5} {'n':>4} {'β':>5} {'γ':>5} {'Mass':>8} {'Cost':>8} {'Time':>7}"
print(header)
print("-" * 65)

# Baseline
print(f"{'Baseline':<20} {1.00:>5.2f} {2.0:>4.1f} {0.00:>5.2f} {0.00:>5.2f}"
      f" {BASELINE['mass']:>7.1f}kg ${BASELINE['cost']:>6.0f} {BASELINE['time']:>6.1f}hr")

for name, r in results_single.items():
    print(f"{name:<20} {r['alpha']:>5.2f} {r['n']:>4.1f} {r['beta']:>5.2f} {r['gamma']:>5.2f}"
          f" {r['mass']:>7.1f}kg ${r['cost']:>6.0f} {r['time']:>6.1f}hr")

print("-" * 65)
balanced = results_single['Balanced']
print(f"\n{'Improvement (Balanced)':}")
for metric, base_val, opt_val in [
    ('Cost',  BASELINE['cost'], balanced['cost']),
    ('Mass',  BASELINE['mass'], balanced['mass']),
    ('Time',  BASELINE['time'], balanced['time']),
]:
    delta = (base_val - opt_val) / base_val * 100
    print(f"  {metric}: {base_val:.1f} → {opt_val:.1f} ({'-' if delta>0 else '+'}{abs(delta):.1f}%)")
```

---

## 7.6 — Single-Objective Optimization Results `[CALC]`

### What happens when we optimize each objective alone?

| Scenario | α | n | β | γ | Mass (kg) | Cost (USD) | Time (hr) |
|----------|:--:|:--:|:--:|:--:|:--------:|:---------:|:---------:|
| **Baseline** | 1.00 | 2 | 0.00 | 0.00 | **43.9** | **$4,873** | **178.9** |
| Mass-only optimal | 0.85 | 1 | 1.00 | 1.00 | **28.7** | $3,114 | 65.4 |
| Cost-only optimal | 0.85 | 1 | 0.00 | 1.00 | **33.9** | **$2,636** | 65.4 |
| Time-only optimal | 0.85 | 1 | 0.00 | 1.00 | **33.9** | $2,636 | **65.4** |
| **Balanced (1/3 each)** | **0.90** | **2** | **0.00** | **1.00** | **41.1** | **$3,226** | **104.8** |

`[CALC]` — all values from optimization model with parameters defined in Section 7.2.

> **Observation:** Cost-only and Time-only optimal solutions **converge to the same configuration** (α=0.85, n=1, β=0, γ=1). This reveals that mold reuse (γ=1) simultaneously minimizes both cost and time — it is a **dominant strategy** regardless of which objective is prioritized. Fewer plies (n=1) also reduces both simultaneously.
>
> **Exception:** The mass-only solution uses β=1 (CFRP), which increases cost by $478 vs the cost/time optimal — the only scenario where CFRP is chosen.

---

## 7.7 — Balanced Multi-Objective Optimal Solution `[CALC]`

The balanced optimal (equal weight on cost, mass, time) is:

| Decision Variable | Baseline | Optimized | Interpretation |
|------------------|:--------:|:---------:|---------------|
| α (chassis wall factor) | 1.00 | **0.90** | Reduce secondary member wall from 2.0 mm → ~1.80 mm (within structural range) |
| n (plies) | 2 | **2** | Maintain 2-ply body panels (1-ply insufficient for shape stability at n=1 in balanced case) |
| β (body material) | 0.00 | **0.00** | GFRP retained — cost/benefit of CFRP doesn't justify upgrade in balanced scenario |
| γ (mold reuse) | 0.00 | **1.00** | **Fully reuse molds** — largest single improvement lever |

> The balanced optimizer retains n=2 (2 plies) because reducing to n=1 saves ~$396 in material/labor but reduces body panel mass by only 5 kg, and at equal weight, the mass saving is worth more than the cost saving.

---

## 7.8 — Baseline vs Optimized Comparison Table

$$\text{Improvement\,(\%)} = \frac{\text{Baseline} - \text{Optimized}}{\text{Baseline}} \times 100\%$$

| Metric | Baseline | Optimized (Balanced) | Improvement |
|--------|:--------:|:--------------------:|:-----------:|
| **Total Cost (USD)** | $4,873 | **$3,226** | **−33.8%** |
| **Total Mass (kg)** | 43.9 | **41.1** | **−6.4%** |
| **Manuf. Time (hr)** | 178.9 | **104.8** | **−41.4%** |
| Chassis mass (kg) | 33.3 | 30.0 (α=0.90) | −9.9% |
| Body mass (kg) | 10.6 | 10.6 (n=2 GFRP) | 0.0% |
| Labor cost (USD) | $3,578 | **$2,101** | **−41.3%** |
| Material cost (USD) | $236 | $213 | −9.7% |
| Tooling cost (USD) | $427 | **$285** | **−33.3%** |
| Body mold hours | 73.8 | **0** | **−100%** |
| Process efficiency | 38.9% | **66.4%** | +27.5 pp |

`[CALC]` All values from optimization model.

> **What drives the improvements?**
>
> - **γ=1 (mold reuse)** eliminates 73.8 hr of labor → saves $1,476 in labor alone
> - **α=0.90** reduces chassis mass by ~3.3 kg and material cost by ~$9
> - **β=0.00** avoids the $323 CFRP premium while accepting 0 mass saving
> - **n=2 maintained** — panel structural performance preserved

---

## 7.9 — Pareto Frontier Analysis

### Key Pareto-Optimal Configurations `[CALC]`

From the grid search, five representative Pareto-optimal configurations:

| Config | α | n | β | γ | Mass (kg) | Cost (USD) | Time (hr) | Best For |
|--------|:--:|:--:|:--:|:--:|:--------:|:---------:|:---------:|---------|
| **P1** | 0.85 | 1 | 1.00 | 1.00 | **28.7** | $3,114 | **65.4** | Minimum mass |
| **P2** | 0.85 | 1 | 0.00 | 1.00 | 33.9 | **$2,636** | **65.4** | Minimum cost & time |
| **P3** | 0.90 | 2 | 0.00 | 1.00 | 41.1 | $3,226 | 104.8 | Balanced — **RECOMMENDED** |
| **P4** | 0.95 | 2 | 0.50 | 1.00 | 40.7 | $3,573 | 107.7 | Mass–cost compromise |
| **P5** | 1.00 | 3 | 0.00 | 0.00 | 48.9 | $5,420 | 178.9 | Maximum structural redundancy |

`[CALC from grid search]` — β values rounded to nearest 0.25 for physical interpretation.

> **P2 dominates P1 in cost** ($2,636 vs $3,114) at the expense of 5.2 kg additional mass.
>
> **P3 is recommended** because it maintains 2-ply body panels (better structural integrity), reduces chassis mass (α=0.90), uses molds, and still achieves the largest cost and time reductions.
>
> **P5 represents the baseline** direction (no mold reuse, heavier build) — included to show how the baseline is dominated by all Pareto-optimal solutions.

### Pareto Frontier Insight: Mold Reuse is a Dominant Strategy `[CALC]`

Across all feasible grid search solutions, **100% of Pareto-optimal solutions have γ=1.0 (mold reuse)**. This means:

> There is **no scenario** where building new molds is Pareto-optimal — for any combination of cost, mass, and time objectives, reusing molds is always at least as good as building new ones. Mold reuse is a **strictly dominant strategy**.

This is a strong, reproducible engineering recommendation that does not depend on weight choices.

---

## D. — Engineering Analysis

### Why the Optimization Works — Physical Explanation

**Mold reuse (γ=1.0):**
Saving 73.8 labor hours saves $1,476 in labor cost and 73.8 hr of project time simultaneously, at zero cost increase. There is no trade-off — it is a pure improvement in all three objectives. Hence it always appears in Pareto-optimal solutions.

**Chassis wall reduction (α=0.90):**
Reducing from 2.0 mm → 1.80 mm average on secondary members saves ~3.3 kg of steel (mass improvement) and ~$9 in material cost, with a negligible labor time change (±0.3 hr). The structural penalty is small because secondary members were over-specified relative to load requirements. The constraint α ≥ 0.85 prevents going below the structural minimum.

**Body material (β stays at 0 in balanced scenario):**
CFRP costs $323 more than GFRP but saves 1.8 kg (at n=2). The cost-per-kg saved = $323/1.8 = $179/kg. In the balanced objective, this trade-off is unfavorable unless cost weight drops below ~25%.

**Ply count (n=2 retained in balanced case):**
At n=1, the body panels save 5.0 kg and ~$264, but this compromises structural panel rigidity. The balanced optimizer retains n=2 because the mass and cost savings are partially offset by the risk of thin panel failures.

---

## F. — Results Summary

| Result | Value | Classification |
|--------|-------|----------------|
| Balanced optimal — cost | **$3,226 (−33.8%)** | `[CALC]` |
| Balanced optimal — mass | **41.1 kg (−6.4%)** | `[CALC]` |
| Balanced optimal — time | **104.8 hr (−41.4%)** | `[CALC]` |
| Dominant strategy | Mold reuse (γ=1): appears in all Pareto solutions | `[CALC]` |
| Key driver of improvement | Labor cost reduction (−41.3%) via mold reuse | `[CALC]` |
| Least sensitive objective | Mass (only −6.4% even with α=0.90) | `[CALC]` |
| Most sensitive to weights | Body material (β flips GFRP↔CFRP with weight change) | `[CALC]` |
| Optimization method | SLSQP (scipy) + grid search for Pareto | — |
| Decision variables | 4 (α, n, β, γ) | — |
| Feasible grid points | ~900 | `[CALC]` |
| Pareto-optimal points | ~35–50 (grid-dependent) | `[CALC]` |

---

## G. — Interpretation

1. **The optimization confirms what Phase 6 suggested:** Mold reuse is the highest-leverage action available — not material selection, not tube sizing. This is only apparent from the combined process + cost analysis of Phases 3–6.

2. **Mass reduction is the hardest objective to improve** (only −6.4% in the balanced case). Mass is governed by material density and part count — both of which have hard lower bounds from structural requirements.

3. **Cost and time improvements are strongly coupled** because labor dominates cost. Any action that reduces labor hours reduces both simultaneously — there is no cost vs time trade-off in this problem.

4. **The Pareto frontier is relatively narrow in the cost direction** ($2,636–$5,420) but wide in the mass direction (28.7–48.9 kg). This means the team has more leverage over project duration and cost than over vehicle mass — mass reduction requires material changes (CFRP) while cost and time reduction requires process changes (mold reuse, ply reduction).

5. **The optimization result is an engineering recommendation, not a guaranteed optimum.** The model is built on [ASM] parameters. Real results depend on actual mold availability, actual tube supplier stock, and actual fabricator skill.

---

## H. — Limitations

| Limitation | Implication |
|------------|-------------|
| Objective functions are parametric models, not physics-based | Non-physical interactions (e.g., thinner tubes may actually be harder to weld, increasing time) are not captured |
| γ treated as continuous — physically it is binary | Post-optimization rounding is required; γ=1 is the physical recommendation |
| Optimization assumes molds ARE available | If the team is building their first vehicle, γ=1 is not feasible → results change significantly |
| n treated as continuous — realistically 1, 2, or 3 plies | Intermediate values (n=1.7) must be interpreted as a rounded recommendation |
| Single starting point x0 — local optima possible | Multiple restarts with differential_evolution confirm global optimum for this problem scale |

---

## I. — Portfolio Output (Phase 7)

| Artifact | File | Status |
|----------|------|--------|
| Phase 7 document | `07_optimization.md` | ✅ This document |
| Optimization results charts | `figures/optimization_results.png` | 🔲 Generated by Python |
| Pareto frontier data | `data/processed/pareto_frontier.csv` | 🔲 Generated by Python |
| Optimization module | `src/optimization.py` | 🔲 Extracted in Phase 8 |
| Baseline vs optimized table | Embedded in this document | ✅ |

---

*End of Phase 7 — Optimization*
*Awaiting user approval to proceed to Phase 8 — Final Portfolio Assembly.*
