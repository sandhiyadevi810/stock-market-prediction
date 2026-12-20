"""
05_generate_seed_sql.py
-----------------------
Generates supabase/seed_data.sql directly from the cleaned CSV files so
you can load all Phase 2 data into Supabase PostgreSQL via SQL Editor
without needing API keys in a .env file.
"""

from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
STACKS_PATH = BASE_DIR / "data" / "raw" / "technology_stacks_raw.csv"
CLEANED_PATH = BASE_DIR / "data" / "processed" / "stack_dataset_cleaned.csv"
OUT_SQL = BASE_DIR / "supabase" / "seed_data.sql"


def sql_str(value) -> str:
    return "'" + str(value).replace("'", "''") + "'"


def main() -> None:
    stacks = pd.read_csv(STACKS_PATH)
    cleaned = pd.read_csv(CLEANED_PATH)

    lines = [
        "-- =====================================================================",
        "-- Stack Prediction Analysis System - Phase 2 Seed Data (PostgreSQL)",
        "-- Run supabase/schema.sql FIRST, then run this file in SQL Editor.",
        "-- Note: Scores are prototype estimates and requirements are synthetic.",
        "-- =====================================================================",
        "",
        "BEGIN;",
        "",
        "-- 1. Insert 6 technology stacks (safe to re-run)",
    ]

    for _, r in stacks.iterrows():
        lines.append(
            "INSERT INTO public.technology_stacks "
            "(stack_name, frontend, backend, database_name, programming_language, "
            "maintenance_difficulty, project_suitability, source_type) VALUES ("
            f"{sql_str(r['stack_name'])}, {sql_str(r['frontend'])}, {sql_str(r['backend'])}, "
            f"{sql_str(r['database_name'])}, {sql_str(r['programming_language'])}, "
            f"{sql_str(r['maintenance_difficulty'])}, {sql_str(r['project_suitability'])}, "
            f"{sql_str(r['score_source_type'])}) "
            "ON CONFLICT (stack_name) DO NOTHING;"
        )

    lines.extend(["", "-- 2. Refresh stack_metrics (6 rows)", "DELETE FROM public.stack_metrics;"])
    for _, r in stacks.iterrows():
        lines.append(
            "INSERT INTO public.stack_metrics "
            "(stack_id, performance_score, scalability_score, security_score, "
            "development_cost, complexity_level, metric_source_type) "
            f"SELECT id, {float(r['performance_score']):.2f}, {float(r['scalability_score']):.2f}, "
            f"{float(r['security_score']):.2f}, {float(r['development_cost']):.2f}, "
            f"{sql_str(r['complexity_level'])}, {sql_str('Assigned Prototype Estimate')} "
            f"FROM public.technology_stacks WHERE stack_name = {sql_str(r['stack_name'])};"
        )

    lines.extend([
        "",
        f"-- 3. Refresh cleaned synthetic prototype project_requirements ({len(cleaned)} rows)",
        "DELETE FROM public.project_requirements;",
    ])
    for _, r in cleaned.iterrows():
        lines.append(
            "INSERT INTO public.project_requirements "
            "(project_type, expected_users, budget, performance_requirement, "
            "scalability_requirement, security_requirement, recommended_stack_id, "
            "suitability_score, record_type) "
            f"SELECT {sql_str(r['project_type'])}, {sql_str(r['expected_users'])}, "
            f"{sql_str(r['budget'])}, {sql_str(r['performance_requirement'])}, "
            f"{sql_str(r['scalability_requirement'])}, {sql_str(r['security_requirement'])}, "
            f"id, {float(r['suitability_score']):.2f}, {sql_str(r['record_type'])} "
            f"FROM public.technology_stacks WHERE stack_name = {sql_str(r['technology_stack'])};"
        )

    lines.extend(["", "COMMIT;", ""])
    OUT_SQL.write_text("\n".join(lines), encoding="utf-8")
    print(f"Generated {OUT_SQL} ({len(lines)} lines, {len(cleaned)} requirement rows).")


if __name__ == "__main__":
    main()
