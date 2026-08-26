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

warnings.filterwarnings("ignore")

# ─────────────────────────────────────────────────────────
# 1. BASELINE VALUES [CALC from previous phases]
# ─────────────────────────────────────────────────────────

BASELINE = {
    "cost": 4873.0,  # USD [CALC Phase 5]
    "mass": 43.9,  # kg  [CALC Phase 2]
    "time": 178.9,  # hr  [ASM Phase 3]
    "alpha": 1.0,
    "n": 2.0,
    "beta": 0.0,
    "gamma": 0.0,
}

# Cost model parameters [CALC Phase 5]
PARAMS = {
    "chassis_steel_mat": 89.24,  # USD — scales with alpha
    "gfrp_mat_base": 129.20,  # USD — 2-ply GFRP baseline
    "cfrp_premium": 323.00,  # USD — additional cost for full CFRP
    "dashboard_mat": 6.08,  # USD — fixed
    "chassis_labor_base": 65.5,  # hr — chassis base labor
    "chassis_weld_factor": 0.05,  # sensitivity of chassis labor to alpha
    "body_prod_per_ply": 19.8,  # hr/ply — body production labor rate
    "mold_labor": 73.8,  # hr — mold fabrication (saved when gamma=1)
    "labor_rate": 20.0,  # USD/hr
    "tooling_chassis": 250.0,  # USD — chassis tooling (jig, dies)
    "tooling_body_base": 177.0,  # USD — body tooling at gamma=0
    "tooling_mold_savings": 0.8,  # fraction saved with mold reuse
    "fixed_cost": 631.0,  # USD — machine + energy + consumables + scrap
    "cfrp_density_ratio": 0.821,  # CFRP/GFRP density (1560/1900)
    "mass_chassis_fixed": 5.12,  # kg — roll hoop + bracing (fixed)
    "mass_chassis_scale": 28.18,  # kg — scalable 1018 chassis mass
    "mass_body_per_ply": 5.0,  # kg/ply (GFRP)
    "mass_dashboard": 0.61,  # kg — fixed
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
    mass_chassis = PARAMS["mass_chassis_fixed"] + PARAMS["mass_chassis_scale"] * alpha
    mass_body = (
        PARAMS["mass_body_per_ply"]
        * n
        * (1 - (1 - PARAMS["cfrp_density_ratio"]) * beta)
    )
    return mass_chassis + mass_body + PARAMS["mass_dashboard"]


def cost_obj(x):
    """
    f2: Total manufacturing cost [CALC]
    x = [alpha, n, beta, gamma]
    """
    alpha, n, beta, gamma = x
    p = PARAMS

    # Material cost
    c_mat = (
        p["chassis_steel_mat"] * alpha
        + (p["gfrp_mat_base"] + p["cfrp_premium"] * beta) * (n / 2)
        + p["dashboard_mat"]
    )

    # Labor cost
    chassis_labor = p["chassis_labor_base"] * (
        1 + p["chassis_weld_factor"] * (alpha - 1)
    )
    body_prod_labor = p["body_prod_per_ply"] * n
    mold_labor = p["mold_labor"] * (1 - gamma)
    c_lab = p["labor_rate"] * (chassis_labor + body_prod_labor + mold_labor)

    # Tooling cost
    c_tool = p["tooling_chassis"] + p["tooling_body_base"] * (
        1 - p["tooling_mold_savings"] * gamma
    )

    return c_mat + c_lab + c_tool + p["fixed_cost"]


def time_obj(x):
    """
    f3: Total active manufacturing time [CALC]
    x = [alpha, n, beta, gamma]
    """
    alpha, n, beta, gamma = x
    p = PARAMS
    t_chassis = p["chassis_labor_base"] * (1 + p["chassis_weld_factor"] * (alpha - 1))
    t_body_prod = p["body_prod_per_ply"] * n
    t_mold = p["mold_labor"] * (1 - gamma)
    return t_chassis + t_body_prod + t_mold


def normalized_weighted_obj(x, weights):
    """
    Weighted sum of normalized objectives [CALC]
    weights = (w_mass, w_cost, w_time), sum to 1
    """
    w1, w2, w3 = weights
    f1_norm = mass_obj(x) / BASELINE["mass"]
    f2_norm = cost_obj(x) / BASELINE["cost"]
    f3_norm = time_obj(x) / BASELINE["time"]
    return w1 * f1_norm + w2 * f2_norm + w3 * f3_norm


# Validate at baseline [CALC]
x_base = [BASELINE["alpha"], BASELINE["n"], BASELINE["beta"], BASELINE["gamma"]]
print("=" * 55)
print("BASELINE VALIDATION  [CALC]")
print("=" * 55)
print(f"  Mass:  {mass_obj(x_base):.2f} kg  (target: {BASELINE['mass']:.1f} kg)")
print(f"  Cost:  ${cost_obj(x_base):.2f}  (target: ${BASELINE['cost']:.0f})")
print(f"  Time:  {time_obj(x_base):.2f} hr  (target: {BASELINE['time']:.1f} hr)")

# ─────────────────────────────────────────────────────────
# 3. CONSTRAINTS
# ─────────────────────────────────────────────────────────

M_MAX = 50.0  # kg [ASM]
B_MAX = 6000.0  # USD [ASM]
T_MAX = 250.0  # hr [ASM]

constraints = [
    {"type": "ineq", "fun": lambda x: M_MAX - mass_obj(x)},  # C1
    {"type": "ineq", "fun": lambda x: B_MAX - cost_obj(x)},  # C2
    {"type": "ineq", "fun": lambda x: T_MAX - time_obj(x)},  # C3
    {"type": "ineq", "fun": lambda x: x[1] - 1.0},  # C4: n >= 1
]

bounds = [
    (0.85, 1.15),  # alpha [ASM C5, C6]
    (1.0, 3.0),  # n
    (0.0, 1.0),  # beta
    (0.0, 1.0),  # gamma
]

# ─────────────────────────────────────────────────────────
# 4. SINGLE-OBJECTIVE OPTIMIZATION [CALC]
# ─────────────────────────────────────────────────────────

x0 = [1.0, 2.0, 0.0, 0.5]  # starting point

results_single = {}
for obj_name, obj_fn, w in [
    ("Mass-Only", lambda x: mass_obj(x) / BASELINE["mass"], (1, 0, 0)),
    ("Cost-Only", lambda x: cost_obj(x) / BASELINE["cost"], (0, 1, 0)),
    ("Time-Only", lambda x: time_obj(x) / BASELINE["time"], (0, 0, 1)),
    (
        "Balanced",
        lambda x: normalized_weighted_obj(x, (1 / 3, 1 / 3, 1 / 3)),
        (1 / 3, 1 / 3, 1 / 3),
    ),
]:
    res = minimize(
        obj_fn,
        x0,
        method="SLSQP",
        bounds=bounds,
        constraints=constraints,
        options={"ftol": 1e-9, "maxiter": 1000},
    )
    x_opt = res.x
    results_single[obj_name] = {
        "alpha": x_opt[0],
        "n": x_opt[1],
        "beta": x_opt[2],
        "gamma": x_opt[3],
        "mass": mass_obj(x_opt),
        "cost": cost_obj(x_opt),
        "time": time_obj(x_opt),
        "converged": res.success,
    }

# ─────────────────────────────────────────────────────────
# 5. PARETO FRONTIER — GRID SEARCH [CALC]
# ─────────────────────────────────────────────────────────

print("\nGenerating Pareto frontier via grid search...")

# Discretize decision space
alpha_vals = np.linspace(0.85, 1.15, 10)
n_vals = np.array([1.0, 1.5, 2.0, 2.5, 3.0])
beta_vals = np.linspace(0.0, 1.0, 6)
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
                    all_points.append(
                        {
                            "alpha": alpha,
                            "n": n,
                            "beta": beta,
                            "gamma": gamma,
                            "mass": m,
                            "cost": c,
                            "time": t,
                        }
                    )

df_all = pd.DataFrame(all_points)


# Identify Pareto-optimal solutions (non-dominated)
def is_dominated(row, df):
    """Returns True if row is dominated by any other row in df."""
    return (
        (df["mass"] <= row["mass"])
        & (df["cost"] <= row["cost"])
        & (df["time"] <= row["time"])
        & (
            (df["mass"] < row["mass"])
            | (df["cost"] < row["cost"])
            | (df["time"] < row["time"])
        )
    ).any()


pareto_mask = ~df_all.apply(lambda r: is_dominated(r, df_all), axis=1)
df_pareto = df_all[pareto_mask].reset_index(drop=True)

print(f"Total feasible points: {len(df_all)}")
print(f"Pareto-optimal points: {len(df_pareto)}")

# ─────────────────────────────────────────────────────────
# 6. VISUALIZATIONS
# ─────────────────────────────────────────────────────────

fig = plt.figure(figsize=(18, 13))
fig.suptitle(
    "Multi-Objective Optimization — SEFP-01 Manufacturing\n"
    "[CALC] from [ASM] parameters — see Phase 7 documentation",
    fontsize=13,
    fontweight="bold",
)

# --- Plot 1: Cost vs Mass Pareto ---
ax1 = fig.add_subplot(2, 3, 1)
ax1.scatter(
    df_all["cost"],
    df_all["mass"],
    c="lightgray",
    s=8,
    alpha=0.4,
    label="Feasible (all)",
)
ax1.scatter(
    df_pareto["cost"],
    df_pareto["mass"],
    c="#e74c3c",
    s=40,
    zorder=5,
    label="Pareto-optimal",
)
ax1.scatter(
    BASELINE["cost"],
    BASELINE["mass"],
    c="#3498db",
    s=120,
    marker="*",
    zorder=10,
    label=f"Baseline",
)
ax1.set_xlabel("Total Cost (USD)")
ax1.set_ylabel("Total Mass (kg)")
ax1.set_title("Cost vs Mass\nPareto Frontier")
ax1.legend(fontsize=8)
ax1.xaxis.set_major_formatter(plt.FuncFormatter(lambda v, _: f"${v:,.0f}"))

# --- Plot 2: Cost vs Time Pareto ---
ax2 = fig.add_subplot(2, 3, 2)
ax2.scatter(df_all["cost"], df_all["time"], c="lightgray", s=8, alpha=0.4)
ax2.scatter(
    df_pareto["cost"],
    df_pareto["time"],
    c="#2ecc71",
    s=40,
    zorder=5,
    label="Pareto-optimal",
)
ax2.scatter(
    BASELINE["cost"],
    BASELINE["time"],
    c="#3498db",
    s=120,
    marker="*",
    zorder=10,
    label="Baseline",
)
ax2.set_xlabel("Total Cost (USD)")
ax2.set_ylabel("Manufacturing Time (hr)")
ax2.set_title("Cost vs Time\nPareto Frontier")
ax2.legend(fontsize=8)
ax2.xaxis.set_major_formatter(plt.FuncFormatter(lambda v, _: f"${v:,.0f}"))

# --- Plot 3: Mass vs Time Pareto ---
ax3 = fig.add_subplot(2, 3, 3)
ax3.scatter(df_all["mass"], df_all["time"], c="lightgray", s=8, alpha=0.4)
ax3.scatter(
    df_pareto["mass"],
    df_pareto["time"],
    c="#f39c12",
    s=40,
    zorder=5,
    label="Pareto-optimal",
)
ax3.scatter(
    BASELINE["mass"],
    BASELINE["time"],
    c="#3498db",
    s=120,
    marker="*",
    zorder=10,
    label="Baseline",
)
ax3.set_xlabel("Total Mass (kg)")
ax3.set_ylabel("Manufacturing Time (hr)")
ax3.set_title("Mass vs Time\nPareto Frontier")
ax3.legend(fontsize=8)

# --- Plot 4: Single-objective comparison bar chart ---
ax4 = fig.add_subplot(2, 3, 4)
scenarios = ["Baseline"] + list(results_single.keys())
costs_ = [BASELINE["cost"]] + [results_single[k]["cost"] for k in results_single]
masses_ = [BASELINE["mass"]] + [results_single[k]["mass"] for k in results_single]
times_ = [BASELINE["time"]] + [results_single[k]["time"] for k in results_single]

x_pos = np.arange(len(scenarios))
w_ = 0.25
ax4.bar(
    x_pos - w_,
    np.array(costs_) / 1000,
    w_,
    label="Cost (÷$1000)",
    color="#3498db",
    alpha=0.85,
)
ax4.bar(x_pos, masses_, w_, label="Mass (kg)", color="#e74c3c", alpha=0.85)
ax4.bar(
    x_pos + w_,
    np.array(times_) / 10,
    w_,
    label="Time (÷10 hr)",
    color="#2ecc71",
    alpha=0.85,
)
ax4.set_xticks(x_pos)
ax4.set_xticklabels(scenarios, rotation=30, ha="right", fontsize=8)
ax4.set_title("Optimization Scenarios\n(Cost÷$1000 | Mass | Time÷10)")
ax4.legend(fontsize=8)
ax4.set_ylabel("Scaled Value")

# --- Plot 5: Improvement % vs Baseline ---
ax5 = fig.add_subplot(2, 3, 5)
categories = ["Cost Reduction", "Mass Reduction", "Time Reduction"]
balanced = results_single["Balanced"]
improv = [
    (BASELINE["cost"] - balanced["cost"]) / BASELINE["cost"] * 100,
    (BASELINE["mass"] - balanced["mass"]) / BASELINE["mass"] * 100,
    (BASELINE["time"] - balanced["time"]) / BASELINE["time"] * 100,
]
bar_colors_ = ["#3498db", "#e74c3c", "#2ecc71"]
bars = ax5.barh(categories, improv, color=bar_colors_, alpha=0.85, edgecolor="white")
for bar, val in zip(bars, improv):
    ax5.text(
        bar.get_width() + 0.3,
        bar.get_y() + bar.get_height() / 2,
        f"{val:.1f}%",
        va="center",
        fontsize=10,
        fontweight="bold",
    )
ax5.set_xlabel("Improvement vs Baseline (%)")
ax5.set_title("Balanced Optimal\nImprovement over Baseline")
ax5.set_xlim(0, 55)
ax5.axvline(x=0, color="black", linewidth=0.8)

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
        x0,
        method="SLSQP",
        bounds=bounds,
        constraints=constraints,
        options={"ftol": 1e-9, "maxiter": 500},
    )
    opt_costs.append(cost_obj(res.x))
    opt_masses.append(mass_obj(res.x))

ax6.plot(opt_costs, opt_masses, "o-", color="#9b59b6", linewidth=2, markersize=5)
ax6.scatter(
    BASELINE["cost"],
    BASELINE["mass"],
    c="#3498db",
    s=150,
    marker="*",
    zorder=10,
    label="Baseline",
)
for i, w in enumerate(weight_grid[::5]):
    ax6.annotate(
        f"w_cost={w:.1f}",
        (opt_costs[i * 5], opt_masses[i * 5]),
        xytext=(5, 5),
        textcoords="offset points",
        fontsize=7,
    )
ax6.set_xlabel("Total Cost (USD)")
ax6.set_ylabel("Total Mass (kg)")
ax6.set_title("Weight Sensitivity\n(varying w_cost, equal w_mass/w_time)")
ax6.xaxis.set_major_formatter(plt.FuncFormatter(lambda v, _: f"${v:,.0f}"))
ax6.legend(fontsize=8)

plt.tight_layout()
plt.savefig("figures/optimization_results.png", dpi=150, bbox_inches="tight")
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
print(
    f"{'Baseline':<20} {1.00:>5.2f} {2.0:>4.1f} {0.00:>5.2f} {0.00:>5.2f}"
    f" {BASELINE['mass']:>7.1f}kg ${BASELINE['cost']:>6.0f} {BASELINE['time']:>6.1f}hr"
)

for name, r in results_single.items():
    print(
        f"{name:<20} {r['alpha']:>5.2f} {r['n']:>4.1f} {r['beta']:>5.2f} {r['gamma']:>5.2f}"
        f" {r['mass']:>7.1f}kg ${r['cost']:>6.0f} {r['time']:>6.1f}hr"
    )

print("-" * 65)
balanced = results_single["Balanced"]
print(f"\n{'Improvement (Balanced)':}")
for metric, base_val, opt_val in [
    ("Cost", BASELINE["cost"], balanced["cost"]),
    ("Mass", BASELINE["mass"], balanced["mass"]),
    ("Time", BASELINE["time"], balanced["time"]),
]:
    delta = (base_val - opt_val) / base_val * 100
    print(
        f"  {metric}: {base_val:.1f} → {opt_val:.1f} ({'-' if delta > 0 else '+'}{abs(delta):.1f}%)"
    )
