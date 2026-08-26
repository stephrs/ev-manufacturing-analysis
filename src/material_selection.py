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

process_data = pd.DataFrame(
    {
        "stage_id": list(range(1, 29)),
        "stage_name": [
            "Material Procurement",
            "Incoming Inspection",
            "Layout & Marking",
            "Tube Cutting",
            "Tube Bending",
            "Tube Notching",
            "Jig Fabrication",
            "Tack Welding",
            "Pre-Weld Check",
            "Full TIG Welding",
            "Post-Weld Dim. Check",
            "Weld Visual Insp.",
            "Weld Grinding",
            "Bracket Drilling",
            "Bracket Welding",
            "Surface Prep",
            "Primer & Paint",
            "Final Chassis Insp.",
            "Panel Design Final",
            "Foam Plug Fab",
            "Plug Surface Finishing",
            "Mold Manufacturing",
            "Mold Finishing",
            "Panel Layup",
            "Curing",
            "Demolding",
            "Trimming & Drilling",
            "Surface Finish & Paint",
        ],
        "stream": (["Chassis"] * 18) + (["Body"] * 10),
        "process_hr": [
            0.5,
            0.5,
            1.0,
            3.5,
            3.0,
            5.5,
            6.0,
            4.0,
            0.0,
            9.0,
            0.0,
            0.0,
            2.0,
            2.5,
            3.0,
            2.5,
            3.5,
            0.0,
            6.0,
            16.0,
            20.0,
            18.0,
            6.0,
            12.0,
            0.0,
            3.0,
            7.0,
            12.0,
        ],
        "setup_hr": [
            0.0,
            0.1,
            0.2,
            0.5,
            1.0,
            0.5,
            1.0,
            0.5,
            0.2,
            0.5,
            0.3,
            0.2,
            0.2,
            0.5,
            0.5,
            0.3,
            0.5,
            0.5,
            0.5,
            1.0,
            0.5,
            1.5,
            0.3,
            0.5,
            0.1,
            0.0,
            0.5,
            1.0,
        ],
        "insp_hr": [
            0.0,
            0.5,
            0.2,
            0.5,
            0.5,
            1.0,
            0.5,
            0.5,
            1.5,
            0.5,
            1.5,
            1.5,
            0.5,
            0.5,
            0.5,
            0.3,
            0.5,
            2.0,
            0.5,
            1.0,
            1.0,
            1.0,
            0.5,
            1.0,
            0.5,
            0.5,
            1.0,
            0.5,
        ],
        "VA_hr": [
            0.0,
            0.0,
            0.0,
            3.5,
            3.0,
            5.5,
            0.0,
            4.0,
            0.0,
            9.0,
            0.0,
            0.0,
            0.0,
            2.5,
            3.0,
            0.0,
            3.5,
            0.0,
            0.0,
            0.0,
            0.0,
            0.0,
            0.0,
            12.0,
            0.6,
            3.0,
            7.0,
            12.0,
        ],
        "classification": [
            "NVAN",
            "NVAN",
            "NVAN",
            "VA",
            "VA",
            "VA",
            "NVAN",
            "VA",
            "NVAN",
            "VA",
            "NVAN",
            "NVAN",
            "NVAN",
            "VA",
            "VA",
            "NVAN",
            "VA",
            "NVAN",
            "NVAN",
            "NVAN",
            "NVAN",
            "NVAN",
            "NVAN",
            "VA",
            "VA/NVA",
            "VA",
            "VA",
            "VA",
        ],
    }
)

process_data["total_active_hr"] = (
    process_data["process_hr"] + process_data["setup_hr"] + process_data["insp_hr"]
)

# ─────────────────────────────────────────────────────────
# 2. EFFICIENCY METRICS [CALC]
# ─────────────────────────────────────────────────────────

total_active = process_data["total_active_hr"].sum()
total_va = process_data["VA_hr"].sum()
total_nvan = total_active - total_va
elapsed_nva = 80  # cure waiting [ASM]
total_lead = total_active + elapsed_nva

print("=" * 55)
print("PROCESS EFFICIENCY METRICS  [CALC from ASM]")
print("=" * 55)
print(f"Total active labor hours:  {total_active:.1f} hr")
print(
    f"  Value-Added (VA):        {total_va:.1f} hr ({total_va / total_active * 100:.1f}%)"
)
print(
    f"  Non-Value-Added Nec.:    {total_nvan:.1f} hr ({total_nvan / total_active * 100:.1f}%)"
)
print(f"Elapsed NVA (cure wait):   {elapsed_nva:.0f} hr")
print(f"Total lead time:           {total_lead:.1f} hr")
print(f"\nProcess Eff. (active):     {total_va / total_active * 100:.1f}%")
print(f"Process Eff. (lead time):  {total_va / total_lead * 100:.1f}%")

# Stream-level breakdown
for stream in ["Chassis", "Body"]:
    df_s = process_data[process_data["stream"] == stream]
    va_s = df_s["VA_hr"].sum()
    tot_s = df_s["total_active_hr"].sum()
    print(
        f"\n{stream} — VA: {va_s:.1f}hr / Total: {tot_s:.1f}hr = {va_s / tot_s * 100:.1f}%"
    )

# ─────────────────────────────────────────────────────────
# 3. BOTTLENECK CHART
# ─────────────────────────────────────────────────────────

# Top 10 stages by total active time
top10 = process_data.nlargest(10, "total_active_hr").sort_values("total_active_hr")

colors = {"Chassis": "#3498db", "Body": "#e74c3c"}
bar_colors = [colors[s] for s in top10["stream"]]

fig, axes = plt.subplots(1, 2, figsize=(16, 6))
fig.suptitle(
    "Process Efficiency Analysis — SEFP-01\n"
    "[ASM] process times | [SYN] defect data — see documentation",
    fontsize=12,
    fontweight="bold",
)

# Bottleneck horizontal bar chart
ax1 = axes[0]
bars = ax1.barh(
    top10["stage_name"],
    top10["total_active_hr"],
    color=bar_colors,
    alpha=0.85,
    edgecolor="white",
    linewidth=0.5,
)
ax1.set_xlabel("Total Active Time (hr)", fontsize=10)
ax1.set_title("Top 10 Stages by Duration\n(Bottleneck Analysis)", fontweight="bold")
ax1.axvline(
    x=top10["total_active_hr"].max(),
    color="red",
    linestyle="--",
    alpha=0.5,
    label=f"Max: {top10['total_active_hr'].max():.1f} hr",
)

# Add value labels
for bar, val in zip(bars, top10["total_active_hr"]):
    ax1.text(
        bar.get_width() + 0.2,
        bar.get_y() + bar.get_height() / 2,
        f"{val:.1f}h",
        va="center",
        fontsize=8,
    )

legend_handles = [
    mpatches.Patch(color="#3498db", label="Chassis Stream"),
    mpatches.Patch(color="#e74c3c", label="Body Stream"),
]
ax1.legend(handles=legend_handles, loc="lower right", fontsize=8)
ax1.set_xlim(0, 28)

# ─────────────────────────────────────────────────────────
# 4. PARETO DEFECT CHART [SYN]
# ─────────────────────────────────────────────────────────

defect_data = pd.DataFrame(
    {
        "defect_type": [
            "Poor tube notch fit",
            "Composite air entrapment",
            "Weld porosity",
            "Tube cut length error",
            "Composite dry spot",
            "Post-weld distortion",
            "Tube bend angle error",
            "Weld undercut",
            "GFRP edge delamination",
            "Paint adhesion failure",
            "Bracket misalignment",
        ],
        "frequency": [18, 15, 12, 10, 8, 5, 4, 3, 3, 1, 1],
    }
)
defect_data = defect_data.sort_values("frequency", ascending=False).reset_index(
    drop=True
)
defect_data["cumulative_pct"] = (
    defect_data["frequency"].cumsum() / defect_data["frequency"].sum() * 100
)

ax2 = axes[1]
ax2_twin = ax2.twinx()

bar_colors_pareto = [
    "#e74c3c" if p <= 80 else "#95a5a6" for p in defect_data["cumulative_pct"]
]

bars2 = ax2.bar(
    range(len(defect_data)),
    defect_data["frequency"],
    color=bar_colors_pareto,
    alpha=0.85,
    edgecolor="white",
)
ax2_twin.plot(
    range(len(defect_data)),
    defect_data["cumulative_pct"],
    "k-o",
    markersize=5,
    linewidth=2,
    label="Cumulative %",
)
ax2_twin.axhline(
    y=80, color="red", linestyle="--", linewidth=1.5, alpha=0.7, label="80% line"
)

ax2.set_xticks(range(len(defect_data)))
ax2.set_xticklabels(
    [d[:20] + "…" if len(d) > 20 else d for d in defect_data["defect_type"]],
    rotation=40,
    ha="right",
    fontsize=7,
)
ax2.set_ylabel("Defect Frequency [SYN]", fontsize=9)
ax2_twin.set_ylabel("Cumulative % [CALC from SYN]", fontsize=9)
ax2_twin.set_ylim(0, 115)
ax2.set_title(
    "Pareto Defect Analysis\n[SYN] Synthetic dataset — not real data", fontweight="bold"
)
ax2_twin.legend(loc="center right", fontsize=8)

# Annotate 80% line crossing
crossing_idx = (defect_data["cumulative_pct"] >= 80).idxmax()
ax2_twin.annotate(
    f"80% of defects\nfrom top {crossing_idx + 1} types",
    xy=(crossing_idx, 80),
    xytext=(crossing_idx + 1, 65),
    arrowprops=dict(arrowstyle="->", color="red"),
    fontsize=8,
    color="red",
)

plt.tight_layout()
plt.savefig("figures/process_efficiency.png", dpi=150, bbox_inches="tight")
plt.show()

# ─────────────────────────────────────────────────────────
# 5. VA/NVAN STACKED BAR BY STREAM
# ─────────────────────────────────────────────────────────

fig3, ax3 = plt.subplots(figsize=(10, 5))

streams = ["Chassis", "Body", "Combined"]
va_hrs = [34.5, 35.1, 69.6]
nvan_hrs = [31.0, 78.3, 109.3]
nva_hrs = [0, 80, 80]  # elapsed cure (body + combined)

x3 = np.arange(len(streams))
width3 = 0.45

b_va = ax3.bar(x3, va_hrs, width3, label="Value-Added (VA)", color="#2ecc71", alpha=0.9)
b_nvan = ax3.bar(
    x3,
    nvan_hrs,
    width3,
    bottom=va_hrs,
    label="Non-VA Necessary (NVAN)",
    color="#f39c12",
    alpha=0.9,
)
b_nva = ax3.bar(
    x3,
    nva_hrs,
    width3,
    bottom=[v + n for v, n in zip(va_hrs, nvan_hrs)],
    label="Non-VA Waste/Wait (NVA)",
    color="#e74c3c",
    alpha=0.7,
)

# Add efficiency % labels
for i, (va, nvan, nva) in enumerate(zip(va_hrs, nvan_hrs, nva_hrs)):
    eff = va / (va + nvan) * 100
    ax3.text(
        i,
        va / 2,
        f"{eff:.1f}%\nVA",
        ha="center",
        va="center",
        fontsize=10,
        fontweight="bold",
        color="white",
    )

ax3.set_xticks(x3)
ax3.set_xticklabels(streams, fontsize=11)
ax3.set_ylabel("Hours", fontsize=11)
ax3.set_title(
    "Value-Added Analysis by Manufacturing Stream\n"
    "[ASM] process times — see Phase 3 documentation",
    fontsize=11,
    fontweight="bold",
)
ax3.legend(loc="upper left", fontsize=9)
ax3.yaxis.set_major_formatter(plt.FuncFormatter(lambda v, _: f"{v:.0f} hr"))

plt.tight_layout()
plt.savefig("figures/value_added_analysis.png", dpi=150, bbox_inches="tight")
plt.show()
