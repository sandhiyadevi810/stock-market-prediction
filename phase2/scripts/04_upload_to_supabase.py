"""
04_upload_to_supabase.py
------------------------
Uploads the prepared Phase 2 data into Supabase (PostgreSQL):
  1. technology_stacks      (6 stack reference rows)
  2. stack_metrics          (6 prototype metric rows linked by stack_id)
  3. project_requirements   (cleaned synthetic prototype rows)

Before running:
  1. Run supabase/schema.sql in your Supabase Dashboard -> SQL Editor.
  2. Copy .env.example to .env and fill in SUPABASE_URL and SUPABASE_KEY.
  3. Install optional packages: pip install supabase python-dotenv
"""

import os
from pathlib import Path
import pandas as pd
from dotenv import load_dotenv
from supabase import create_client, Client

BASE_DIR = Path(__file__).resolve().parent.parent
STACKS_PATH = BASE_DIR / "data" / "raw" / "technology_stacks_raw.csv"
CLEANED_PATH = BASE_DIR / "data" / "processed" / "stack_dataset_cleaned.csv"


def get_supabase_client() -> Client:
    load_dotenv(BASE_DIR / ".env")
    url = os.getenv("SUPABASE_URL")
    key = os.getenv("SUPABASE_KEY")
    if not url or not key or "your-project-ref" in url:
        raise ValueError(
            "Missing SUPABASE_URL or SUPABASE_KEY. "
            "Copy phase2/.env.example to phase2/.env and add your Supabase project values."
        )
    return create_client(url, key)


def main() -> None:
    supabase = get_supabase_client()
    stacks_df = pd.read_csv(STACKS_PATH)
    cleaned_df = pd.read_csv(CLEANED_PATH)

    # 1. Upsert technology_stacks (safe to re-run without duplicates!)
    stack_rows = [
        {
            "stack_name": str(r["stack_name"]),
            "frontend": str(r["frontend"]),
            "backend": str(r["backend"]),
            "database_name": str(r["database_name"]),
            "programming_language": str(r["programming_language"]),
            "maintenance_difficulty": str(r["maintenance_difficulty"]),
            "project_suitability": str(r["project_suitability"]),
            "source_type": str(r["score_source_type"]),
        }
        for _, r in stacks_df.iterrows()
    ]
    supabase.table("technology_stacks").upsert(stack_rows, on_conflict="stack_name").execute()
    print(f"Upserted {len(stack_rows)} rows into technology_stacks.")

    # Fetch generated stack IDs so foreign keys match correctly
    db_stacks = supabase.table("technology_stacks").select("id, stack_name").execute().data
    stack_id_map = {row["stack_name"]: row["id"] for row in db_stacks}

    # 2. Replace stack_metrics cleanly for the 6 stacks (prevents duplicate metric rows on re-run)
    supabase.table("stack_metrics").delete().neq("id", 0).execute()
    metric_rows = [
        {
            "stack_id": stack_id_map[str(r["stack_name"])],
            "performance_score": float(r["performance_score"]),
            "scalability_score": float(r["scalability_score"]),
            "security_score": float(r["security_score"]),
            "development_cost": float(r["development_cost"]),
            "complexity_level": str(r["complexity_level"]),
            "metric_source_type": "Assigned Prototype Estimate",
        }
        for _, r in stacks_df.iterrows()
    ]
    supabase.table("stack_metrics").insert(metric_rows).execute()
    print(f"Inserted {len(metric_rows)} rows into stack_metrics.")

    # 3. Upload cleaned project_requirements in small batches of 100
    supabase.table("project_requirements").delete().neq("id", 0).execute()
    req_rows = [
        {
            "project_type": str(r["project_type"]),
            "expected_users": str(r["expected_users"]),
            "budget": str(r["budget"]),
            "performance_requirement": str(r["performance_requirement"]),
            "scalability_requirement": str(r["scalability_requirement"]),
            "security_requirement": str(r["security_requirement"]),
            "recommended_stack_id": stack_id_map.get(str(r["technology_stack"])),
            "suitability_score": float(r["suitability_score"]),
            "record_type": str(r.get("record_type", "synthetic_prototype")),
        }
        for _, r in cleaned_df.iterrows()
    ]

    batch_size = 100
    for i in range(0, len(req_rows), batch_size):
        batch = req_rows[i : i + batch_size]
        supabase.table("project_requirements").insert(batch).execute()
    print(f"Inserted {len(req_rows)} rows into project_requirements.")
    print("=== Supabase Upload Complete ===")


if __name__ == "__main__":
    main()
