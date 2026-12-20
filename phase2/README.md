# Phase 2: Dataset Collection and Preparation (VS Code Guide)

This folder contains all Phase 2 deliverables for the **Stack Prediction Analysis System** using **Python, Pandas, NumPy, Matplotlib**, and **Supabase (PostgreSQL)**.

> **Important Note on Honesty & Data Sources**  
> Real-world benchmark datasets matching project requirements to an exact "best" stack are not publicly available. All numerical scores (`performance_score`, `scalability_score`, `security_score`, `development_cost`, `suitability_score`) are **assigned prototype estimates**, and the 360 project-requirement rows are **clearly labelled synthetic prototype records**. They are designed for learning, testing the pipeline, and preparing for Phase 3—not real-world vendor benchmarks.

---

## Folder Structure

```text
phase2/
├── data/
│   ├── raw/
│   │   ├── technology_stacks_raw.csv     # 6 stacks reference table
│   │   └── stack_dataset_raw.csv         # Raw synthetic dataset (includes sample data issues)
│   └── processed/
│       ├── stack_dataset_cleaned.csv     # Cleaned human-readable CSV
│       ├── stack_dataset_encoded.csv     # Encoded & normalized ML-ready CSV
│       ├── X_train.csv / X_test.csv      # 80% / 20% input features (no leakage)
│       ├── y_train.csv / y_test.csv      # 80% / 20% target labels
│       └── preprocessing_summary.json    # Exact cleaning & split statistics
├── scripts/
│   ├── 01_generate_raw_dataset.py        # Creates reproducible raw dataset
│   ├── 02_preprocess_and_split.py        # Cleans, checks outliers, splits 80/20, normalizes
│   ├── 03_visualize_dataset.py           # Generates 4 Matplotlib charts
│   └── 04_upload_to_supabase.py          # Uploads prepared data to Supabase PostgreSQL
├── charts/                               # Generated PNG charts
├── supabase/
│   ├── schema.sql                        # SQL script to create Supabase tables
│   └── seed_data.sql                     # Optional SQL seed file (stack reference data)
├── .env.example                          # Template for Supabase credentials
├── requirements.txt                      # Python packages list
├── PHASE_2_ANALYSIS_REPORT.md            # Complete Phase 2 dataset analysis report
└── README.md                             # This VS Code execution guide
```

---

## Step-by-Step: How to Run in VS Code

### Step 1: Open the Project in VS Code
1. Launch **VS Code**.
2. Click **File → Open Folder...** and open `a:\candy`.
3. Open a terminal inside VS Code (**Terminal → New Terminal**).

### Step 2: Create & Activate a Python Virtual Environment
In the VS Code terminal (PowerShell):

```powershell
cd phase2
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

*(If PowerShell blocks script activation, run `Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned` once, or run `.\.venv\Scripts\python.exe` directly in place of `python`.)*

### Step 3: Install Required Python Packages
```powershell
pip install -r requirements.txt
```

*(If you only want to run the dataset and chart scripts without Supabase first, run `pip install pandas numpy matplotlib`.)*

### Step 4: Run the Dataset & Visualization Scripts
Run each script in order:

```powershell
python scripts/01_generate_raw_dataset.py
python scripts/02_preprocess_and_split.py
python scripts/03_visualize_dataset.py
```

You will see:
- Raw dataset saved in `data/raw/stack_dataset_raw.csv`
- Cleaned & split CSVs saved in `data/processed/`
- 4 PNG charts saved in `charts/`

### Step 5: Set Up Supabase (PostgreSQL)
1. Go to [supabase.com](https://supabase.com), sign in, and create a free project.
2. Open **SQL Editor → New query** in the Supabase dashboard.
3. Copy and paste the contents of `supabase/schema.sql`, then click **Run**. This creates:
   - `technology_stacks`
   - `stack_metrics`
   - `project_requirements`
4. Optional quick upload method A (**SQL Editor**): run `supabase/seed_data.sql` to insert the 6 stacks, metrics, and cleaned records directly via SQL—no API key required!
5. Automated upload method B (**Python script**):
   - Copy `.env.example` to `.env` inside `phase2/`.
   - Fill in `SUPABASE_URL` and `SUPABASE_KEY` (found in **Project Settings → API** in Supabase). Use the **service_role** key locally only when running the bulk loader if Row Level Security (RLS) is enabled—never commit `.env` to GitHub!
   - Run:
     ```powershell
     python scripts/04_upload_to_supabase.py
     ```
6. Open **Table Editor** in Supabase to verify your rows are stored in all three tables.

---

## Reminder
No machine learning model training is performed in Phase 2. Phase 2 prepares clean, verified, split datasets ready for **Phase 3: Technology Stack Analysis**.
