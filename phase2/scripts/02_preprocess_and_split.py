"""
02_preprocess_and_split.py
--------------------------
Performs full, beginner-friendly data preprocessing for Phase 2 using ONLY
Python, Pandas, and NumPy (NO ML model training yet!):

Steps performed:
1. Load raw CSV dataset.
2. Remove exact duplicate records BEFORE splitting (prevents leakage).
3. Standardize text casing/whitespace and identify invalid/impossible values.
4. Detect outliers using the IQR (Interquartile Range) method.
5. Create a clean, human-readable dataset (stack_dataset_cleaned.csv).
6. Perform a reproducible STRATIFIED 80% / 20% Train-Test Split FIRST,
   separating input features (X) and target labels (y).
   * Note on preventing TARGET LEAKAGE:
     stack-level attributes (performance_score, scalability_score,
     development_cost, complexity_level) are NOT included in X because
     a user does not know them before choosing a stack! They stay in
     stack_dataset_cleaned.csv and Supabase stack_metrics for analysis.
7. Fit imputers, encoders, and Min-Max normalizer ONLY on X_train, then
   transform both X_train and X_test (prevents DATA LEAKAGE).
8. Save all processed CSV files and a JSON summary report.
"""

import json
from pathlib import Path
import numpy as np
import pandas as pd

RANDOM_SEED = 42
TEST_SIZE = 0.20

BASE_DIR = Path(__file__).resolve().parent.parent
RAW_PATH = BASE_DIR / "data" / "raw" / "stack_dataset_raw.csv"
PROCESSED_DIR = BASE_DIR / "data" / "processed"

VALID_PROJECT_TYPES = {
    "E-commerce", "Blog/CMS", "Portfolio", "SaaS Dashboard", "Social Media",
    "Education/LMS", "Healthcare", "FinTech", "Booking System", "Enterprise Portal",
}
VALID_EXPECTED_USERS = [
    "Small (<1K)", "Medium (1K-50K)", "Large (50K-500K)", "Enterprise (500K+)"
]
VALID_BUDGETS = ["Low", "Medium", "High"]
VALID_PERFORMANCE = ["Standard", "High", "Very High"]
VALID_SCALABILITY = ["Low", "Moderate", "High"]
VALID_SECURITY = ["Basic", "Moderate", "High"]
VALID_COMPLEXITY = ["Low", "Medium", "High"]
VALID_STACKS = {
    "MERN Stack",
    "MEAN Stack",
    "Django + PostgreSQL",
    "Java Spring Boot + MySQL",
    "Python Flask + PostgreSQL",
    "React + Node.js + MongoDB",
}

# Canonical lookup dictionaries for case-insensitive cleanup
STACK_MAP = {s.lower(): s for s in VALID_STACKS}
PROJECT_TYPE_MAP = {p.lower(): p for p in VALID_PROJECT_TYPES}
USERS_MAP = {u.lower(): u for u in VALID_EXPECTED_USERS}
BUDGET_MAP = {b.lower(): b for b in VALID_BUDGETS}
PERF_MAP = {p.lower(): p for p in VALID_PERFORMANCE}
SCAL_MAP = {s.lower(): s for s in VALID_SCALABILITY}
SEC_MAP = {s.lower(): s for s in VALID_SECURITY}
COMP_MAP = {c.lower(): c for c in VALID_COMPLEXITY}

# Ordinal encoding dictionaries (meaningful order!)
ORDINAL_MAPS = {
    "expected_users": {"Small (<1K)": 1, "Medium (1K-50K)": 2, "Large (50K-500K)": 3, "Enterprise (500K+)": 4},
    "budget": {"Low": 1, "Medium": 2, "High": 3},
    "performance_requirement": {"Standard": 1, "High": 2, "Very High": 3},
    "scalability_requirement": {"Low": 1, "Moderate": 2, "High": 3},
    "security_requirement": {"Basic": 1, "Moderate": 2, "High": 3},
}

# Input features known BEFORE choosing a stack (prevents target leakage)
FEATURE_COLS = [
    "project_type",
    "expected_users",
    "budget",
    "performance_requirement",
    "scalability_requirement",
    "security_requirement",
]
TARGET_COLS = ["technology_stack", "suitability_score"]
NUMERIC_COLS = ["performance_score", "scalability_score", "development_cost", "suitability_score"]


def standardize_column(series: pd.Series, mapping: dict) -> tuple[pd.Series, int]:
    """Strip spaces, fix casing using mapping, and turn unknown strings into NaN."""
    invalid_count = 0
    cleaned_vals = []
    for val in series:
        if pd.isna(val):
            cleaned_vals.append(np.nan)
            continue
        key = str(val).strip().lower()
        if key in mapping:
            cleaned_vals.append(mapping[key])
        else:
            cleaned_vals.append(np.nan)
            invalid_count += 1
    return pd.Series(cleaned_vals, index=series.index, dtype="object"), invalid_count


def detect_iqr_outliers(series: pd.Series) -> tuple[pd.Series, float, float]:
    """Return boolean mask of IQR outliers along with lower and upper fences."""
    clean = series.dropna().astype(float)
    q1 = clean.quantile(0.25)
    q3 = clean.quantile(0.75)
    iqr = q3 - q1
    lower = q1 - 1.5 * iqr
    upper = q3 + 1.5 * iqr
    mask = (series < lower) | (series > upper)
    return mask.fillna(False), float(lower), float(upper)


def stratified_split_indices(y: pd.Series, test_size: float, seed: int) -> tuple[np.ndarray, np.ndarray]:
    """Reproducible stratified 80/20 split using pure NumPy (no sklearn needed)."""
    rng = np.random.default_rng(seed)
    train_idx = []
    test_idx = []
    for cls in sorted(y.unique()):
        cls_indices = y[y == cls].index.to_numpy().copy()
        rng.shuffle(cls_indices)
        n_test = max(1, int(round(len(cls_indices) * test_size)))
        test_idx.extend(cls_indices[:n_test])
        train_idx.extend(cls_indices[n_test:])
    train_arr = np.array(train_idx)
    test_arr = np.array(test_idx)
    rng.shuffle(train_arr)
    rng.shuffle(test_arr)
    return train_arr, test_arr


def encode_features(
    X_train_raw: pd.DataFrame,
    X_test_raw: pd.DataFrame,
) -> tuple[pd.DataFrame, pd.DataFrame, dict]:
    """
    Fit modes, one-hot columns, and min-max bounds ONLY on X_train_raw,
    then transform both X_train_raw and X_test_raw (zero data leakage).
    """
    # 1. Impute missing categorical values using TRAINING SET mode only
    train_modes = {col: X_train_raw[col].mode()[0] for col in FEATURE_COLS}
    X_tr = X_train_raw.fillna(train_modes).copy()
    X_te = X_test_raw.fillna(train_modes).copy()

    # 2. Ordinal encode ordered requirement columns
    for col, mapping in ORDINAL_MAPS.items():
        X_tr[col] = X_tr[col].map(mapping).astype(float)
        X_te[col] = X_te[col].map(mapping).astype(float)

    # 3. One-hot encode nominal column (project_type), aligning test to train columns
    tr_dummies = pd.get_dummies(X_tr["project_type"], prefix="project_type", dtype=float)
    te_dummies = pd.get_dummies(X_te["project_type"], prefix="project_type", dtype=float)
    te_dummies = te_dummies.reindex(columns=tr_dummies.columns, fill_value=0.0)

    X_tr = pd.concat([X_tr.drop(columns=["project_type"]), tr_dummies], axis=1)
    X_te = pd.concat([X_te.drop(columns=["project_type"]), te_dummies], axis=1)

    # 4. Min-Max normalize all numerical features to [0, 1] using TRAINING min/max ONLY
    scaler_stats = {}
    for col in X_tr.columns:
        col_min = float(X_tr[col].min())
        col_max = float(X_tr[col].max())
        denom = col_max - col_min
        if denom == 0:
            X_tr[col] = 0.0
            X_te[col] = 0.0
        else:
            X_tr[col] = ((X_tr[col] - col_min) / denom).round(4)
            X_te[col] = ((X_te[col] - col_min) / denom).clip(0.0, 1.0).round(4)
        scaler_stats[col] = {"min": col_min, "max": col_max}

    return X_tr, X_te, {"train_modes": train_modes, "scaler_stats": scaler_stats}


def main() -> None:
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    summary = {}

    # 1. Load Raw Dataset
    df = pd.read_csv(RAW_PATH)
    summary["raw_rows"] = int(len(df))
    summary["raw_cols"] = int(len(df.columns))
    summary["raw_missing_total"] = int(df.isna().sum().sum())
    summary["raw_missing_by_col"] = {k: int(v) for k, v in df.isna().sum().items() if v > 0}
    print(f"Loaded raw dataset: {df.shape[0]} rows x {df.shape[1]} columns")

    # 2. Remove exact duplicate rows BEFORE splitting
    dup_count = int(df.duplicated().sum())
    df = df.drop_duplicates().reset_index(drop=True)
    summary["duplicates_removed"] = dup_count
    print(f"Removed exact duplicates: {dup_count} (remaining rows: {len(df)})")

    # 3. Standardize text formatting and catch invalid categories
    invalid_cat_details = {}
    cat_mappings = {
        "project_type": PROJECT_TYPE_MAP,
        "expected_users": USERS_MAP,
        "budget": BUDGET_MAP,
        "performance_requirement": PERF_MAP,
        "scalability_requirement": SCAL_MAP,
        "security_requirement": SEC_MAP,
        "technology_stack": STACK_MAP,
        "complexity_level": COMP_MAP,
    }
    for col, mapping in cat_mappings.items():
        df[col], n_bad = standardize_column(df[col], mapping)
        if n_bad > 0:
            invalid_cat_details[col] = n_bad
    summary["invalid_categorical_flagged"] = invalid_cat_details
    print(f"Invalid categorical values turned into NaN: {invalid_cat_details}")

    # 4. Identify impossible numeric values and convert to NaN
    for col in NUMERIC_COLS:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    invalid_num_details = {}
    bad_cost = (df["development_cost"] <= 0).fillna(False)
    invalid_num_details["development_cost_nonpositive"] = int(bad_cost.sum())
    df.loc[bad_cost, "development_cost"] = np.nan

    for score_col in ("performance_score", "scalability_score"):
        bad_score = ((df[score_col] < 1.0) | (df[score_col] > 10.0)).fillna(False)
        invalid_num_details[f"{score_col}_out_of_range"] = int(bad_score.sum())
        df.loc[bad_score, score_col] = np.nan

    bad_suit = ((df["suitability_score"] < 0.0) | (df["suitability_score"] > 100.0)).fillna(False)
    invalid_num_details["suitability_score_out_of_range"] = int(bad_suit.sum())
    df.loc[bad_suit, "suitability_score"] = np.nan
    summary["invalid_numeric_flagged"] = invalid_num_details
    print(f"Invalid numeric values turned into NaN: {invalid_num_details}")

    # 5. Outlier detection using IQR method
    #    - First compute global IQR report for transparency (note: multi-stack data
    #      naturally has spread across cheap student stacks vs enterprise stacks).
    #    - For fixing true data-entry errors in development_cost, apply a WITHIN-STACK
    #      extreme IQR fence (Q1 - 3*IQR, Q3 + 3*IQR) so legitimate enterprise stack
    #      costs (like Spring Boot ~$32k) are preserved while typos ($185k-$210k) are fixed!
    outlier_report = {}
    for col in NUMERIC_COLS:
        mask, lower, upper = detect_iqr_outliers(df[col])
        outlier_report[col] = {
            "global_iqr_count": int(mask.sum()),
            "global_lower_fence": round(lower, 2),
            "global_upper_fence": round(upper, 2),
        }

    # Within-stack extreme IQR check for development_cost
    cost_fixed_rows = []
    for stack_name, grp in df.groupby("technology_stack", dropna=True):
        clean_vals = grp["development_cost"].dropna().astype(float)
        if len(clean_vals) < 4:
            continue
        q1 = clean_vals.quantile(0.25)
        q3 = clean_vals.quantile(0.75)
        iqr = max(q3 - q1, 500.0)
        low_f = q1 - 3.0 * iqr
        high_f = q3 + 3.0 * iqr
        stack_mask = (grp["development_cost"] < low_f) | (grp["development_cost"] > high_f)
        if stack_mask.any():
            clean_median = float(clean_vals[~stack_mask.loc[clean_vals.index]].median())
            for idx in grp.index[stack_mask]:
                bad_val = float(df.loc[idx, "development_cost"])
                cost_fixed_rows.append({"row": int(idx), "stack": stack_name, "original": bad_val, "replaced_with": round(clean_median, 0)})
                df.loc[idx, "development_cost"] = round(clean_median, 0)

    outlier_report["within_stack_cost_outliers_fixed"] = cost_fixed_rows
    summary["outliers_iqr"] = outlier_report
    print(f"Within-stack cost outliers fixed: {cost_fixed_rows}")

    # Drop any row missing target label technology_stack (safety check)
    df = df.dropna(subset=["technology_stack"]).reset_index(drop=True)

    # 6. Create clean, human-readable dataset (stack_dataset_cleaned.csv)
    #    For reporting/visualization convenience, fill remaining missing values cleanly.
    df_cleaned = df.copy()
    for col in FEATURE_COLS + ["complexity_level"]:
        df_cleaned[col] = df_cleaned[col].fillna(df_cleaned[col].mode()[0])
    for col in NUMERIC_COLS:
        df_cleaned[col] = df_cleaned[col].fillna(df_cleaned[col].median()).round(2)
    df_cleaned["development_cost"] = df_cleaned["development_cost"].round(0).astype(int)

    cleaned_path = PROCESSED_DIR / "stack_dataset_cleaned.csv"
    df_cleaned.to_csv(cleaned_path, index=False)
    summary["cleaned_rows"] = int(len(df_cleaned))
    summary["cleaned_missing_total"] = int(df_cleaned.isna().sum().sum())
    summary["cleaned_stack_distribution"] = {
        k: int(v) for k, v in df_cleaned["technology_stack"].value_counts().items()
    }
    print(f"Saved cleaned dataset: {cleaned_path} ({len(df_cleaned)} rows)")

    # 7. Stratified 80% / 20% Train-Test Split BEFORE fitting encoders/scalers (zero leakage!)
    X_raw = df[FEATURE_COLS].copy()
    y_all = df[TARGET_COLS].copy()
    # If suitability_score had a missing value, handle it cleanly inside train/test split
    train_idx, test_idx = stratified_split_indices(y_all["technology_stack"], TEST_SIZE, RANDOM_SEED)

    X_train_raw = X_raw.iloc[train_idx].reset_index(drop=True)
    X_test_raw = X_raw.iloc[test_idx].reset_index(drop=True)
    y_train = y_all.iloc[train_idx].reset_index(drop=True)
    y_test = y_all.iloc[test_idx].reset_index(drop=True)

    # Fill missing suitability_score (if any) using TRAINING median only
    suit_train_median = float(y_train["suitability_score"].median())
    y_train["suitability_score"] = y_train["suitability_score"].fillna(suit_train_median).round(2)
    y_test["suitability_score"] = y_test["suitability_score"].fillna(suit_train_median).round(2)

    # Fit imputers, encoders, and Min-Max normalizer ONLY on X_train_raw
    X_train_enc, X_test_enc, fit_meta = encode_features(X_train_raw, X_test_raw)

    # Save target label mapping for Phase 3 reference
    stack_label_map = {name: i for i, name in enumerate(sorted(VALID_STACKS))}
    y_train["technology_stack_id"] = y_train["technology_stack"].map(stack_label_map)
    y_test["technology_stack_id"] = y_test["technology_stack"].map(stack_label_map)

    # Save split CSV files
    X_train_enc.to_csv(PROCESSED_DIR / "X_train.csv", index=False)
    X_test_enc.to_csv(PROCESSED_DIR / "X_test.csv", index=False)
    y_train.to_csv(PROCESSED_DIR / "y_train.csv", index=False)
    y_test.to_csv(PROCESSED_DIR / "y_test.csv", index=False)

    # Save combined ML-ready encoded dataset (train + test joined with split indicator)
    train_part = pd.concat([X_train_enc, y_train], axis=1)
    train_part["split"] = "train"
    test_part = pd.concat([X_test_enc, y_test], axis=1)
    test_part["split"] = "test"
    df_encoded = pd.concat([train_part, test_part], ignore_index=True)
    df_encoded.to_csv(PROCESSED_DIR / "stack_dataset_encoded.csv", index=False)

    # Record summary metrics
    summary["random_seed"] = RANDOM_SEED
    summary["train_rows"] = int(len(X_train_enc))
    summary["test_rows"] = int(len(X_test_enc))
    summary["train_ratio"] = round(len(X_train_enc) / (len(X_train_enc) + len(X_test_enc)), 4)
    summary["test_ratio"] = round(len(X_test_enc) / (len(X_train_enc) + len(X_test_enc)), 4)
    summary["encoded_feature_count"] = int(len(X_train_enc.columns))
    summary["encoded_feature_columns"] = list(X_train_enc.columns)
    summary["stack_label_map"] = stack_label_map
    summary["train_stack_distribution"] = {
        k: int(v) for k, v in y_train["technology_stack"].value_counts().items()
    }
    summary["test_stack_distribution"] = {
        k: int(v) for k, v in y_test["technology_stack"].value_counts().items()
    }
    summary["train_modes_used_for_imputation"] = fit_meta["train_modes"]
    summary["suitability_train_median"] = suit_train_median
    summary["cost_summary_cleaned"] = {
        "min": int(df_cleaned["development_cost"].min()),
        "median": int(df_cleaned["development_cost"].median()),
        "mean": round(float(df_cleaned["development_cost"].mean()), 2),
        "max": int(df_cleaned["development_cost"].max()),
    }

    with open(PROCESSED_DIR / "preprocessing_summary.json", "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2)

    print("\n=== Preprocessing & Split Complete ===")
    print(f"X_train: {X_train_enc.shape} | y_train: {y_train.shape}")
    print(f"X_test:  {X_test_enc.shape} | y_test:  {y_test.shape}")
    print(f"Saved encoded dataset: {PROCESSED_DIR / 'stack_dataset_encoded.csv'}")
    print(f"Saved summary JSON:    {PROCESSED_DIR / 'preprocessing_summary.json'}")


if __name__ == "__main__":
    main()
