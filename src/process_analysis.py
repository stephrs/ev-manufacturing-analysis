"""
Phase 5: Manufacturing Cost Analysis
Data-Driven Manufacturing Analysis for an Electric Vehicle Prototype
Classification: [CALC] from [ASM] assumptions — see documentation
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import plotly.graph_objects as go

# ─────────────────────────────────────────────────────────
# 1. LOAD & DEFINE COST DATA
# ─────────────────────────────────────────────────────────

# Aggregate cost summary (Scenario B — Baseline)
cost_categories = {
    "Material": {"Chassis": 101.16, "Body": 135.28},
    "Labor": {"Chassis": 1310.00, "Body": 2268.00},
    "Machine": {"Chassis": 187.00, "Body": 16.00},
    "Energy": {"Chassis": 14.50, "Body": 1.56},
    "Tooling": {"Chassis": 250.00, "Body": 177.00},
    "Consumables": {"Chassis": 127.00, "Body": 263.00},
    "Scrap": {"Chassis": 8.07, "Body": 14.33},
}

cost_df = pd.DataFrame(cost_categories).T
cost_df["Total"] = cost_df["Chassis"] + cost_df["Body"]
cost_df["Pct_of_Total"] = cost_df["Total"] / cost_df["Total"].sum() * 100

print("=" * 55)
print("COST BREAKDOWN — SCENARIO B (BASELINE)  [CALC]")
print("=" * 55)
print(cost_df[["Chassis", "Body", "Total", "Pct_of_Total"]].round(2))
print(f"\nTotal: ${cost_df['Total'].sum():.2f}")

# ─────────────────────────────────────────────────────────
# 2. THREE-SCENARIO COMPARISON
# ─────────────────────────────────────────────────────────

scenarios = {
    "A — Low-Cost": {"Cost": 4086, "Mass": 46.0, "Time": 163.9},
    "B — Balanced": {"Cost": 4873, "Mass": 43.9, "Time": 178.9},
    "C — Lightweight": {"Cost": 5419, "Mass": 38.5, "Time": 188.9},
}

scenario_df = pd.DataFrame(scenarios).T
scenario_df["Cost_per_kg_vs_A"] = (
    (scenario_df["Cost"] - scenario_df.loc["A — Low-Cost", "Cost"])
    / (scenario_df.loc["A — Low-Cost", "Mass"] - scenario_df["Mass"])
).replace([np.inf, -np.inf], 0)

print("\n" + "=" * 55)
print("SCENARIO COMPARISON  [CALC]")
print("=" * 55)
print(scenario_df.round(2))

# ─────────────────────────────────────────────────────────
# 3. VISUALIZATIONS
# ─────────────────────────────────────────────────────────

fig, axes = plt.subplots(1, 3, figsize=(18, 6))
fig.suptitle(
    "Manufacturing Cost Analysis — SEFP-01\n"
    "[CALC] from [ASM] assumptions — Synthetic dataset",
    fontsize=13,
    fontweight="bold",
)

# Plot 1: Cost category breakdown (pie)
ax1 = axes[0]
colors = ["#e74c3c", "#3498db", "#2ecc71", "#f39c12", "#9b59b6", "#1abc9c", "#e67e22"]
wedges, texts, autotexts = ax1.pie(
    cost_df["Total"],
    labels=cost_df.index,
    autopct="%1.1f%%",
    colors=colors,
    startangle=140,
    pctdistance=0.80,
)
for at in autotexts:
    at.set_fontsize(8)
ax1.set_title("Total Cost by Category\n(Baseline Scenario B)", fontweight="bold")

# Plot 2: Cost by stream — stacked bar
ax2 = axes[1]
x = np.arange(len(cost_df.index))
width = 0.35
bars1 = ax2.bar(
    x - width / 2,
    cost_df["Chassis"],
    width,
    label="Chassis",
    color="#3498db",
    alpha=0.85,
)
bars2 = ax2.bar(
    x + width / 2,
    cost_df["Body"],
    width,
    label="Body Panels",
    color="#e74c3c",
    alpha=0.85,
)
ax2.set_xlabel("Cost Category", fontsize=10)
ax2.set_ylabel("Cost (USD)", fontsize=10)
ax2.set_title("Cost by Category and Stream", fontweight="bold")
ax2.set_xticks(x)
ax2.set_xticklabels(cost_df.index, rotation=35, ha="right", fontsize=8)
ax2.legend()
ax2.yaxis.set_major_formatter(plt.FuncFormatter(lambda v, _: f"${v:,.0f}"))

# Plot 3: Scenario comparison — grouped bar
ax3 = axes[2]
scenario_names = list(scenarios.keys())
x3 = np.arange(len(scenario_names))
width3 = 0.25

costs = [s["Cost"] for s in scenarios.values()]
masses = [s["Mass"] * 100 for s in scenarios.values()]  # scale for visibility
times = [s["Time"] * 20 for s in scenarios.values()]  # scale for visibility

b1 = ax3.bar(
    x3 - width3, costs, width3, label="Total Cost (USD)", color="#3498db", alpha=0.85
)
b2 = ax3.bar(x3, masses, width3, label="Mass × 100 (kg)", color="#e74c3c", alpha=0.85)
b3 = ax3.bar(
    x3 + width3, times, width3, label="Time × 20 (hr)", color="#2ecc71", alpha=0.85
)

ax3.set_title("Scenario Comparison\n(Cost, Mass×100, Time×20)", fontweight="bold")
ax3.set_xticks(x3)
ax3.set_xticklabels(scenario_names, rotation=20, ha="right", fontsize=9)
ax3.legend(fontsize=8)
ax3.set_ylabel("Scaled Value", fontsize=10)

plt.tight_layout()
plt.savefig("figures/cost_analysis.png", dpi=150, bbox_inches="tight")
plt.show()

# ─────────────────────────────────────────────────────────
# 4. LABOR RATE SENSITIVITY ANALYSIS
# ─────────────────────────────────────────────────────────

labor_rates = np.arange(10, 36, 1)  # $10–$35/hr
total_hours = 178.9  # Scenario B

# Non-labor costs (fixed)
fixed_cost = cost_df["Total"].sum() - 3578.00  # remove baseline labor

total_costs = fixed_cost + labor_rates * total_hours

fig2, ax = plt.subplots(figsize=(9, 5))
ax.plot(labor_rates, total_costs, "b-o", markersize=4, linewidth=2)
ax.axhline(
    y=6000, color="r", linestyle="--", linewidth=1.5, label="Budget ceiling ($6,000)"
)
ax.axvline(
    x=20, color="g", linestyle="--", linewidth=1.5, label="Baseline rate ($20/hr)"
)
ax.fill_between(
    labor_rates,
    total_costs,
    6000,
    where=(total_costs <= 6000),
    alpha=0.15,
    color="green",
    label="Within budget",
)
ax.set_xlabel("Labor Rate (USD/hr)", fontsize=11)
ax.set_ylabel("Total Manufacturing Cost (USD)", fontsize=11)
ax.set_title(
    "Total Cost Sensitivity to Labor Rate — Scenario B\n[CALC] from [ASM] assumptions",
    fontsize=11,
    fontweight="bold",
)
ax.legend()
ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda v, _: f"${v:,.0f}"))
ax.grid(True, alpha=0.3)

# Mark budget ceiling crossing point
breakeven_rate = (6000 - fixed_cost) / total_hours
ax.annotate(
    f"Budget exceeded\nat ${breakeven_rate:.1f}/hr",
    xy=(breakeven_rate, 6000),
    xytext=(breakeven_rate + 2, 6200),
    arrowprops=dict(arrowstyle="->", color="red"),
    color="red",
    fontsize=9,
)

plt.tight_layout()
plt.savefig("figures/labor_rate_sensitivity.png", dpi=150, bbox_inches="tight")
plt.show()

print(f"\nLabor rate at which total cost hits $6,000 budget: ${breakeven_rate:.2f}/hr")
print(f"[CALC] Budget remains satisfied up to ${breakeven_rate:.1f}/hr labor rate")
