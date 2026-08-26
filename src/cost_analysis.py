"""
Phase 4: Material Selection — MCDA and Sensitivity Analysis
Data-Driven Manufacturing Analysis for an Electric Vehicle Prototype
Classification: Engineering calculation [CALC] using [ASM] scores

IMPORTANT: Scores and weights are engineering judgments (see documentation).
Results are analytical outputs, not empirical measurements.
"""

import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.cm as cm

# Create output directories if they don't exist
os.makedirs("figures", exist_ok=True)
os.makedirs("data/raw", exist_ok=True)
os.makedirs("data/processed", exist_ok=True)
print("✅ Output directories ready")
print("   figures/       →", os.path.abspath("figures"))
print("   data/raw/      →", os.path.abspath("data/raw"))
print("   data/processed →", os.path.abspath("data/processed"))

# ─────────────────────────────────────────────────────────
# 1. MATERIAL PROPERTIES [REF/CALC]
# ─────────────────────────────────────────────────────────

materials_chassis = ["AISI 1018", "AISI 4130", "6061-T6", "7075-T6"]
materials_body = ["GFRP", "CFRP", "6061-T6 Sheet"]

props_chassis = pd.DataFrame(
    {
        "Material": materials_chassis,
        "Density_kgm3": [7850, 7833, 2700, 2810],
        "YieldStr_MPa": [370, 460, 276, 503],
        "TensileStr_MPa": [440, 560, 310, 572],
        "Modulus_GPa": [200, 205, 68.9, 71.7],
        "Cost_USD_per_kg": [2.00, 4.50, 5.00, 14.00],
        "Specific_Strength": [47.1, 58.7, 102.2, 179.0],  # kN·m/kg [CALC]
        "Specific_Stiffness": [25.5, 26.2, 25.5, 25.5],  # MN·m/kg [CALC]
    }
)

# ─────────────────────────────────────────────────────────
# 2. MCDA SCORING MATRICES [ASM]
# ─────────────────────────────────────────────────────────

# Chassis scores: rows = materials, cols = criteria
# Criteria: [Weight, Strength, Cost, Manufacturability, Availability, Durability]
chassis_scores = np.array(
    [
        [2, 3, 5, 5, 5, 3],  # AISI 1018
        [3, 4, 4, 4, 4, 4],  # AISI 4130
        [4, 2, 3, 3, 5, 4],  # 6061-T6  (Strength score=2 reflects HAZ degradation)
        [5, 1, 1, 1, 3, 2],  # 7075-T6  (Mfg score=1: not weldable)
    ]
)

# Body panel scores: rows = materials, cols = criteria
# Criteria: [Weight, Formability, Cost, Manufacturability, SurfaceFinish, Durability]
body_scores = np.array(
    [
        [4, 5, 4, 4, 3, 3],  # GFRP
        [5, 5, 1, 3, 4, 2],  # CFRP
        [2, 2, 3, 3, 4, 5],  # 6061-T6 Sheet
    ]
)

# ─────────────────────────────────────────────────────────
# 3. SCENARIO WEIGHTS [ASM]
# ─────────────────────────────────────────────────────────

chassis_scenarios = {
    "A — Cost-Focused": [0.10, 0.15, 0.45, 0.20, 0.05, 0.05],
    "B — Weight-Focused": [0.40, 0.25, 0.15, 0.10, 0.05, 0.05],
    "C — Performance": [0.25, 0.40, 0.10, 0.15, 0.05, 0.05],
    "D — Balanced (Base)": [0.20, 0.20, 0.30, 0.20, 0.05, 0.05],
}

body_scenarios = {
    "A — Cost-Focused": [0.20, 0.20, 0.40, 0.10, 0.05, 0.05],
    "B — Weight-Focused": [0.50, 0.20, 0.10, 0.10, 0.05, 0.05],
    "C — Durability": [0.10, 0.20, 0.20, 0.15, 0.10, 0.25],
    "D — Balanced (Base)": [0.30, 0.25, 0.20, 0.15, 0.05, 0.05],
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
    print(f"\n{'=' * 60}")
    print(f"MCDA Results: {application_name}")
    print("=" * 60)
    print(df.round(3))
    winners = df.idxmax(axis=1)
    print("\nWinners per scenario:")
    for s, w in winners.items():
        print(f"  {s}: {w} ({df.loc[s, w]:.3f})")
    return df


chassis_results = run_mcda(
    chassis_scores, chassis_scenarios, materials_chassis, "Chassis Material"
)

body_results = run_mcda(
    body_scores, body_scenarios, materials_body, "Body Panel Material"
)

# ─────────────────────────────────────────────────────────
# 5. VISUALIZATION — Sensitivity Analysis Heatmap
# ─────────────────────────────────────────────────────────

fig, axes = plt.subplots(1, 2, figsize=(14, 5))

for ax, df, title in zip(
    axes,
    [chassis_results, body_results],
    [
        "Chassis Material MCDA — Scenario Sensitivity",
        "Body Panel Material MCDA — Scenario Sensitivity",
    ],
):
    im = ax.imshow(df.values, cmap="RdYlGn", vmin=1.5, vmax=5.0, aspect="auto")
    ax.set_xticks(range(len(df.columns)))
    ax.set_xticklabels(df.columns, rotation=30, ha="right", fontsize=9)
    ax.set_yticks(range(len(df.index)))
    ax.set_yticklabels(df.index, fontsize=9)
    ax.set_title(title, fontsize=11, fontweight="bold")
    for i in range(len(df.index)):
        for j in range(len(df.columns)):
            ax.text(
                j,
                i,
                f"{df.values[i, j]:.2f}",
                ha="center",
                va="center",
                fontsize=10,
                color="black",
                fontweight="bold",
            )
    plt.colorbar(im, ax=ax, label="Weighted Score (1–5)")

plt.suptitle(
    "Material Selection Sensitivity Analysis\n"
    "[CALC] from [ASM] scores — see documentation for scoring rationale",
    fontsize=10,
    style="italic",
)
plt.tight_layout()
plt.savefig("figures/material_sensitivity_heatmap.png", dpi=150, bbox_inches="tight")
plt.show()
