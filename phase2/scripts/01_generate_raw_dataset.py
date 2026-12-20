"""
01_generate_raw_dataset.py
--------------------------
Generates a reproducible, CLEARLY LABELLED SYNTHETIC PROTOTYPE dataset
for the Stack Prediction Analysis System (Phase 2).

IMPORTANT HONESTY NOTE:
- Real-world labelled datasets mapping project requirements directly to the
  "best" technology stack are not publicly available.
- Therefore, all project-requirement rows created by this script are SYNTHETIC
  PROTOTYPE RECORDS generated using transparent domain-inspired rules.
- All numeric stack scores (performance_score, scalability_score, security_score,
  development_cost, suitability_score) are ASSIGNED PROTOTYPE ESTIMATES, NOT
  measured real-world benchmark results.
- Small intentional data quality issues (duplicates, missing values, typos,
  invalid values, and outliers) are injected into the RAW file so that
  02_preprocess_and_split.py can demonstrate real data cleaning steps.
"""

from pathlib import Path
import numpy as np
import pandas as pd

# Fixed random seed for 100% reproducible dataset generation
RANDOM_SEED = 42
rng = np.random.default_rng(RANDOM_SEED)

# Paths relative to phase2/ folder
BASE_DIR = Path(__file__).resolve().parent.parent
STACKS_PATH = BASE_DIR / "data" / "raw" / "technology_stacks_raw.csv"
RAW_OUTPUT_PATH = BASE_DIR / "data" / "raw" / "stack_dataset_raw.csv"

# Allowed project requirement options (consistent with Phase 1)
PROJECT_TYPES = [
    "E-commerce",
    "Blog/CMS",
    "Portfolio",
    "SaaS Dashboard",
    "Social Media",
    "Education/LMS",
    "Healthcare",
    "FinTech",
    "Booking System",
    "Enterprise Portal",
]

EXPECTED_USERS = ["Small (<1K)", "Medium (1K-50K)", "Large (50K-500K)", "Enterprise (500K+)"]
BUDGETS = ["Low", "Medium", "High"]
PERFORMANCE_REQS = ["Standard", "High", "Very High"]
SCALABILITY_REQS = ["Low", "Moderate", "High"]
SECURITY_REQS = ["Basic", "Moderate", "High"]

# Ordinal mappings used ONLY by the transparent prototype scoring rule
LEVEL_USER = {"Small (<1K)": 1, "Medium (1K-50K)": 2, "Large (50K-500K)": 3, "Enterprise (500K+)": 4}
LEVEL_BUDGET = {"Low": 1, "Medium": 2, "High": 3}
LEVEL_3 = {"Standard": 1, "Low": 1, "Basic": 1, "Moderate": 2, "High": 3, "Medium": 2, "Very High": 3}

# Transparent rule-based affinity bonus per project type (prototype assumption)
PROJECT_AFFINITY = {
    "MERN Stack": {
        "E-commerce": 12, "Social Media": 14, "Booking System": 7, "SaaS Dashboard": 6,
    },
    "MEAN Stack": {
        "Enterprise Portal": 13, "SaaS Dashboard": 12, "Booking System": 7, "E-commerce": 6,
    },
    "Django + PostgreSQL": {
        "Education/LMS": 14, "Healthcare": 13, "Blog/CMS": 10, "FinTech": 8,
    },
    "Java Spring Boot + MySQL": {
        "FinTech": 14, "Enterprise Portal": 10, "Healthcare": 8, "E-commerce": 7,
    },
    "Python Flask + PostgreSQL": {
        "Portfolio": 15, "Blog/CMS": 13, "Education/LMS": 8, "Booking System": 5,
    },
    "React + Node.js + MongoDB": {
        "Booking System": 14, "SaaS Dashboard": 12, "Social Media": 11, "E-commerce": 8,
    },
}

# Target score profile expected for each requirement level (fit-matching avoids
# always picking the single highest-scoring enterprise stack for simple apps!)
TARGET_PERF = {"Standard": 7.4, "High": 8.0, "Very High": 8.6}
TARGET_SCAL = {"Low": 7.3, "Moderate": 8.1, "High": 8.8}
TARGET_SEC = {"Basic": 7.2, "Moderate": 8.0, "High": 8.9}
COMPLEXITY_NUM = {"Low": 1, "Medium": 2, "High": 3}

# Realistic ideal stack cost tier per budget
TARGET_COST = {"Low": 13000.0, "Medium": 19500.0, "High": 29000.0}


def compute_suitability(row_req: dict, stack_row: pd.Series) -> float:
    """
    Transparent fit-matching heuristic computing a prototype suitability score (0-100).
    Measures how closely each stack matches the project's ACTUAL needs (avoiding
    both under-engineering and expensive over-engineering).
    """
    stack_name = stack_row["stack_name"]
    perf_s = float(stack_row["performance_score"])
    scal_s = float(stack_row["scalability_score"])
    sec_s = float(stack_row["security_score"])
    cost = float(stack_row["development_cost"])
    comp_lvl = COMPLEXITY_NUM[stack_row["complexity_level"]]

    u_lvl = LEVEL_USER[row_req["expected_users"]]
    b_lvl = LEVEL_BUDGET[row_req["budget"]]

    # Base score
    score = 72.0

    # 1. Project-type fit
    score += PROJECT_AFFINITY.get(stack_name, {}).get(row_req["project_type"], 0.0)

    # 2. Fit-matching distance for performance, scalability, and security
    perf_gap = perf_s - TARGET_PERF[row_req["performance_requirement"]]
    scal_gap = scal_s - TARGET_SCAL[row_req["scalability_requirement"]]
    sec_gap = sec_s - TARGET_SEC[row_req["security_requirement"]]

    # Penalize falling short heavily; mildly penalize unnecessary over-engineering
    score -= abs(perf_gap) * (9.0 if perf_gap < 0 else 2.5)
    score -= abs(scal_gap) * (8.5 if scal_gap < 0 else 2.5)
    score -= abs(sec_gap) * (9.5 if sec_gap < 0 else 2.0)

    # 3. Budget vs. estimated development cost fit
    target_cost = TARGET_COST[row_req["budget"]]
    cost_diff = (cost - target_cost) / 1000.0
    if cost_diff > 0:
        # Exceeding budget hurts more on Low budget
        score -= cost_diff * (1.8 if b_lvl == 1 else 1.1)
    else:
        # Being slightly cheaper than a High budget is only a mild mismatch
        score -= abs(cost_diff) * (0.2 if b_lvl == 1 else 0.45)

    # 4. User scale vs. stack complexity fit
    ideal_comp = 1 if u_lvl == 1 else 2 if u_lvl in (2, 3) else 3
    score -= abs(comp_lvl - ideal_comp) * 3.8

    # 5. Subtle random noise (+/- 2.2) to represent realistic project variation
    score += float(rng.normal(0.0, 2.2))

    return float(np.clip(round(score, 2), 35.0, 98.0))


def main() -> None:
    stacks_df = pd.read_csv(STACKS_PATH)
    n_clean_rows = 360

    records = []
    for _ in range(n_clean_rows):
        req = {
            "project_type": rng.choice(PROJECT_TYPES),
            "expected_users": rng.choice(EXPECTED_USERS),
            "budget": rng.choice(BUDGETS),
            "performance_requirement": rng.choice(PERFORMANCE_REQS),
            "scalability_requirement": rng.choice(SCALABILITY_REQS),
            "security_requirement": rng.choice(SECURITY_REQS),
        }

        # Score all 6 stacks and pick the highest-scoring prototype recommendation
        scores = [compute_suitability(req, s_row) for _, s_row in stacks_df.iterrows()]
        best_idx = int(np.argmax(scores))
        chosen = stacks_df.iloc[best_idx]

        # Slight realistic variation (+/- 5%) around stack baseline cost & +/- 0.1 on scores
        varied_cost = int(round(chosen["development_cost"] * rng.uniform(0.92, 1.08), -2))
        varied_perf = round(float(np.clip(chosen["performance_score"] + rng.uniform(-0.15, 0.15), 1.0, 10.0)), 2)
        varied_scal = round(float(np.clip(chosen["scalability_score"] + rng.uniform(-0.15, 0.15), 1.0, 10.0)), 2)

        records.append({
            "project_type": req["project_type"],
            "expected_users": req["expected_users"],
            "budget": req["budget"],
            "performance_requirement": req["performance_requirement"],
            "scalability_requirement": req["scalability_requirement"],
            "security_requirement": req["security_requirement"],
            "technology_stack": chosen["stack_name"],
            "performance_score": varied_perf,
            "scalability_score": varied_scal,
            "development_cost": varied_cost,
            "complexity_level": chosen["complexity_level"],
            "suitability_score": scores[best_idx],
            "record_type": "synthetic_prototype",
        })

    df_raw = pd.DataFrame(records)

    # ------------------------------------------------------------------
    # Inject small, realistic data quality issues into the RAW CSV so
    # 02_preprocess_and_split.py can demonstrate genuine data cleaning.
    # ------------------------------------------------------------------

    # 1. Inject 12 missing values (NaN) across several columns
    missing_targets = [
        (5, "budget"), (18, "performance_requirement"), (33, "scalability_requirement"),
        (47, "security_requirement"), (62, "expected_users"), (81, "development_cost"),
        (105, "performance_score"), (129, "scalability_score"), (154, "complexity_level"),
        (190, "suitability_score"), (220, "budget"), (275, "project_type"),
    ]
    for idx, col in missing_targets:
        df_raw.loc[idx, col] = np.nan

    # 2. Inject 6 incorrect / inconsistent data entries
    df_raw.loc[12, "budget"] = "  low "                  # extra spaces + wrong case
    df_raw.loc[44, "performance_requirement"] = "HIGH"     # wrong case
    df_raw.loc[95, "technology_stack"] = "mern stack"      # wrong case
    df_raw.loc[140, "expected_users"] = "unknown"          # invalid category
    df_raw.loc[175, "development_cost"] = -5000            # impossible negative cost
    df_raw.loc[210, "performance_score"] = 14.5            # out of valid 1-10 range

    # 3. Inject 3 extreme outliers in development_cost (caught by IQR check)
    df_raw.loc[70, "development_cost"] = 185000
    df_raw.loc[160, "development_cost"] = 210000
    df_raw.loc[250, "development_cost"] = 195000

    # 4. Append 10 exact duplicate rows
    dup_indices = [0, 10, 20, 30, 50, 80, 110, 130, 200, 300]
    df_dups = df_raw.iloc[dup_indices].copy()
    df_raw = pd.concat([df_raw, df_dups], ignore_index=True)

    # Save raw CSV
    RAW_OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    df_raw.to_csv(RAW_OUTPUT_PATH, index=False)

    print("=== Raw Dataset Generated ===")
    print(f"Saved to: {RAW_OUTPUT_PATH}")
    print(f"Total rows (including injected duplicates): {len(df_raw)}")
    print(f"Columns ({len(df_raw.columns)}): {list(df_raw.columns)}")
    print("\nStack distribution (raw):")
    print(df_raw["technology_stack"].value_counts(dropna=False))
    print(f"\nMissing values total: {int(df_raw.isna().sum().sum())}")
    print(f"Exact duplicate rows: {int(df_raw.duplicated().sum())}")


if __name__ == "__main__":
    main()
