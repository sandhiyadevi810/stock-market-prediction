"""
03_visualize_dataset.py
-----------------------
Creates 4 clean, beginner-friendly Matplotlib charts to help understand
the prepared technology stack dataset:

1. 01_stack_comparison.png        - Grouped bar chart (Performance, Scalability, Security)
2. 02_performance_comparison.png  - Performance score comparison across the 6 stacks
3. 03_scalability_comparison.png  - Scalability score comparison across the 6 stacks
4. 04_development_cost.png        - Estimated development cost comparison across the 6 stacks

Every chart clearly notes that scores/costs are "Prototype Estimates (Not Benchmarks)".
"""

from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")  # Non-interactive backend so charts save cleanly in scripts
import matplotlib.pyplot as plt

BASE_DIR = Path(__file__).resolve().parent.parent
STACKS_PATH = BASE_DIR / "data" / "raw" / "technology_stacks_raw.csv"
CHARTS_DIR = BASE_DIR / "charts"

# Short readable labels for chart x-axes
SHORT_LABELS = {
    "MERN Stack": "MERN\nStack",
    "MEAN Stack": "MEAN\nStack",
    "Django + PostgreSQL": "Django +\nPostgreSQL",
    "Java Spring Boot + MySQL": "Spring Boot\n+ MySQL",
    "Python Flask + PostgreSQL": "Flask +\nPostgreSQL",
    "React + Node.js + MongoDB": "React + Node\n+ MongoDB",
}


def setup_style() -> None:
    plt.rcParams.update({
        "figure.facecolor": "white",
        "axes.facecolor": "#f9fafb",
        "axes.edgecolor": "#cbd5e1",
        "axes.grid": True,
        "grid.color": "#e2e8f0",
        "grid.linestyle": "--",
        "grid.linewidth": 0.7,
        "font.size": 10,
        "text.parse_math": False,
    })


def main() -> None:
    setup_style()
    CHARTS_DIR.mkdir(parents=True, exist_ok=True)
    df = pd.read_csv(STACKS_PATH)
    labels = [SHORT_LABELS.get(s, s) for s in df["stack_name"]]
    x = np.arange(len(df))

    # ------------------------------------------------------------------
    # Chart 1: Overall Technology Stack Comparison (Grouped Bar Chart)
    # ------------------------------------------------------------------
    fig, ax = plt.subplots(figsize=(11, 6))
    width = 0.25
    b1 = ax.bar(x - width, df["performance_score"], width, label="Performance", color="#2563eb")
    b2 = ax.bar(x, df["scalability_score"], width, label="Scalability", color="#0d9488")
    b3 = ax.bar(x + width, df["security_score"], width, label="Security", color="#7c3aed")

    ax.set_title(
        "Technology Stack Comparison (Assigned Prototype Estimates, 1-10 Scale)",
        fontsize=13, fontweight="bold", pad=14,
    )
    ax.set_ylabel("Prototype Score (1-10)")
    ax.set_xticks(x)
    ax.set_xticklabels(labels)
    ax.set_ylim(0, 10.8)
    ax.set_axisbelow(True)
    ax.legend(loc="upper left", frameon=True, facecolor="white")

    for bars in (b1, b2, b3):
        for bar in bars:
            h = bar.get_height()
            ax.annotate(f"{h:.1f}", xy=(bar.get_x() + bar.get_width() / 2, h),
                        xytext=(0, 3), textcoords="offset points",
                        ha="center", va="bottom", fontsize=7.5)

    fig.text(0.5, 0.01, "Note: Values are prototype estimates for planning/ML setup — not real-world benchmarks.",
             ha="center", fontsize=8.5, color="#64748b", style="italic")
    plt.tight_layout(rect=[0, 0.03, 1, 1])
    fig.savefig(CHARTS_DIR / "01_stack_comparison.png", dpi=160)
    plt.close(fig)

    # ------------------------------------------------------------------
    # Chart 2: Performance Score Comparison
    # ------------------------------------------------------------------
    df_perf = df.sort_values("performance_score", ascending=True)
    fig, ax = plt.subplots(figsize=(9.5, 5.2))
    bars = ax.barh(
        [SHORT_LABELS.get(s, s).replace("\n", " ") for s in df_perf["stack_name"]],
        df_perf["performance_score"],
        color="#2563eb", height=0.58,
    )
    ax.set_title(
        "Performance Score Comparison (Prototype Estimates, 1-10)",
        fontsize=13, fontweight="bold", pad=12,
    )
    ax.set_xlabel("Performance Score (1-10)")
    ax.set_xlim(0, 10.2)
    ax.set_axisbelow(True)
    for bar in bars:
        w = bar.get_width()
        ax.annotate(f"{w:.1f} / 10", xy=(w, bar.get_y() + bar.get_height() / 2),
                    xytext=(5, 0), textcoords="offset points", va="center", fontsize=9)
    fig.text(0.5, 0.01, "Note: Prototype estimate (not a measured latency/throughput benchmark).",
             ha="center", fontsize=8.5, color="#64748b", style="italic")
    plt.tight_layout(rect=[0, 0.03, 1, 1])
    fig.savefig(CHARTS_DIR / "02_performance_comparison.png", dpi=160)
    plt.close(fig)

    # ------------------------------------------------------------------
    # Chart 3: Scalability Score Comparison
    # ------------------------------------------------------------------
    df_scal = df.sort_values("scalability_score", ascending=True)
    fig, ax = plt.subplots(figsize=(9.5, 5.2))
    bars = ax.barh(
        [SHORT_LABELS.get(s, s).replace("\n", " ") for s in df_scal["stack_name"]],
        df_scal["scalability_score"],
        color="#0d9488", height=0.58,
    )
    ax.set_title(
        "Scalability Score Comparison (Prototype Estimates, 1-10)",
        fontsize=13, fontweight="bold", pad=12,
    )
    ax.set_xlabel("Scalability Score (1-10)")
    ax.set_xlim(0, 10.2)
    ax.set_axisbelow(True)
    for bar in bars:
        w = bar.get_width()
        ax.annotate(f"{w:.1f} / 10", xy=(w, bar.get_y() + bar.get_height() / 2),
                    xytext=(5, 0), textcoords="offset points", va="center", fontsize=9)
    fig.text(0.5, 0.01, "Note: Prototype estimate (not a measured load-testing benchmark).",
             ha="center", fontsize=8.5, color="#64748b", style="italic")
    plt.tight_layout(rect=[0, 0.03, 1, 1])
    fig.savefig(CHARTS_DIR / "03_scalability_comparison.png", dpi=160)
    plt.close(fig)

    # ------------------------------------------------------------------
    # Chart 4: Estimated Development Cost Comparison
    # ------------------------------------------------------------------
    df_cost = df.sort_values("development_cost", ascending=True)
    fig, ax = plt.subplots(figsize=(9.5, 5.2))
    colors = ["#16a34a" if c <= 18000 else "#d97706" if c <= 25000 else "#dc2626"
              for c in df_cost["development_cost"]]
    bars = ax.barh(
        [SHORT_LABELS.get(s, s).replace("\n", " ") for s in df_cost["stack_name"]],
        df_cost["development_cost"],
        color=colors, height=0.58,
    )
    ax.set_title(
        "Estimated MVP Development Cost (USD, Prototype Estimate)",
        fontsize=12.5, fontweight="bold", pad=12,
    )
    ax.set_xlabel("Estimated Development Cost (USD)")
    ax.set_xlim(0, 38000)
    ax.set_axisbelow(True)
    for bar in bars:
        w = bar.get_width()
        ax.annotate(f"${w:,.0f}", xy=(w, bar.get_y() + bar.get_height() / 2),
                    xytext=(5, 0), textcoords="offset points", va="center", fontsize=9)
    fig.text(0.5, 0.01, "Green <= $18k | Amber $18k-$25k | Red > $25k  (Illustrative MVP estimates, not vendor quotes.)",
             ha="center", fontsize=8.5, color="#64748b", style="italic")
    plt.tight_layout(rect=[0, 0.03, 1, 1])
    fig.savefig(CHARTS_DIR / "04_development_cost.png", dpi=160)
    plt.close(fig)

    print("=== Visualizations Generated ===")
    for png in sorted(CHARTS_DIR.glob("*.png")):
        print(f"Saved: {png}")


if __name__ == "__main__":
    main()
