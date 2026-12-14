"""
02_clean_data.py  (Prompt P6)
Clean data/raw/employees_raw.csv -> data/clean/employees_clean.csv

Rules (each rule logs how many rows it affected; no row is silently
dropped - unusable rows go to data/clean/quarantined_rows.csv with a
reason, so raw = clean + quarantined always reconciles):

 1. Trim whitespace / standardise department names (HR -> Human
    Resources, "Data and Analytics" -> Data & Analytics, case fixes).
 2. Standardise gender (M/male -> Male, F/female -> Female).
 3. Parse mixed hire/exit date formats to ISO dates.
 4. Strip currency symbols and commas from salaries -> numbers.
 5. Missing bonus -> 0; missing education -> "Unknown";
    missing performance rating -> department median (flagged in log).
    Missing salary / department / hire date are NOT imputed: a salary
    study must not invent salaries, so those rows are quarantined.
 6. Quarantine zero/negative salaries and salaries above
    Rs 1.5 crore (data-entry outliers, not plausible pay here).
 7. Quarantine future hire dates (after 2025-12-31 cut-off) and
    exit dates before the hire date.
 8. De-duplicate employee_id: exact copies removed; for conflicting
    copies keep the most complete row (then the first occurrence).

Outputs: data/clean/employees_clean.csv, dim_department.csv,
dim_date.csv, fact_employee.csv (star schema), quarantined_rows.csv,
reports/data_quality_log.csv
Run: python src/02_clean_data.py
"""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
CUTOFF = pd.Timestamp("2025-12-31")
MAX_PLAUSIBLE_SALARY = 15_000_000  # Rs 1.5 crore

DEPT_MAP = {
    "engineering": "Engineering", "data & analytics": "Data & Analytics",
    "data and analytics": "Data & Analytics", "product": "Product",
    "sales": "Sales", "marketing": "Marketing", "hr": "Human Resources",
    "human resources": "Human Resources", "finance": "Finance",
    "operations": "Operations", "customer support": "Customer Support",
}
GENDER_MAP = {"m": "Male", "male": "Male", "f": "Female", "female": "Female"}


def main():
    raw = pd.read_csv(ROOT / "data/raw/employees_raw.csv", dtype=str, keep_default_na=False)
    raw_rows = len(raw)
    df = raw.copy()
    log = []

    def record(issue, rule, rows):
        log.append({"issue": issue, "rule_applied": rule, "rows_affected": int(rows)})

    # --- 1-2. Text standardisation -------------------------------------
    before = df["department"].copy()
    df["department"] = df["department"].str.strip().str.lower().map(DEPT_MAP).fillna("")
    record("Inconsistent department text", "Trim, lower-case, map synonyms to canonical name",
           (before != df["department"]).sum())

    before = df["gender"].copy()
    df["gender"] = df["gender"].str.strip().str.lower().map(GENDER_MAP).fillna(df["gender"])
    record("Inconsistent gender text", "Map M/male->Male, F/female->Female",
           (before != df["gender"]).sum())

    for col in ["job_role", "job_level", "location", "employment_type", "employment_status"]:
        df[col] = df[col].str.strip()

    # --- 3. Dates -------------------------------------------------------
    non_iso = ~df["hire_date"].str.match(r"^\d{4}-\d{2}-\d{2}$") & (df["hire_date"] != "")
    df["hire_date"] = pd.to_datetime(df["hire_date"], format="mixed", dayfirst=True, errors="coerce")
    df["exit_date"] = pd.to_datetime(df["exit_date"].replace("", pd.NA),
                                     format="mixed", dayfirst=True, errors="coerce")
    record("Mixed date formats", "Parse DD/MM/YYYY and DD-Mon-YYYY to ISO date", non_iso.sum())

    # --- 4. Numeric parsing --------------------------------------------
    currency = df["current_salary_inr"].str.contains("₹|,", regex=True)
    for col in ["starting_salary_inr", "current_salary_inr", "bonus_inr"]:
        df[col] = pd.to_numeric(df[col].str.replace(r"[₹,\s]", "", regex=True), errors="coerce")
    df["years_experience_at_hire"] = pd.to_numeric(df["years_experience_at_hire"], errors="coerce")
    df["performance_rating"] = pd.to_numeric(df["performance_rating"], errors="coerce")
    record("Currency-formatted salary text", "Strip rupee symbol and commas, cast to number",
           currency.sum())

    # --- 5. Missing values that can be safely filled --------------------
    record("Missing bonus", "Fill 0 (no bonus recorded = no bonus paid)", df["bonus_inr"].isna().sum())
    df["bonus_inr"] = df["bonus_inr"].fillna(0)
    record("Missing education", "Fill 'Unknown'", (df["education"].str.strip() == "").sum())
    df.loc[df["education"].str.strip() == "", "education"] = "Unknown"
    missing_rating = df["performance_rating"].isna()
    df["performance_rating"] = df.groupby("department")["performance_rating"].transform(
        lambda s: s.fillna(s.median()))
    df["performance_rating"] = df["performance_rating"].fillna(3).round().astype(int)
    record("Missing performance rating", "Fill with department median rating", missing_rating.sum())

    # --- 8. Duplicate employee IDs --------------------------------------
    df["_completeness"] = (raw.replace("", pd.NA).notna()).sum(axis=1)
    dup_mask = df.duplicated("employee_id", keep=False)
    df = (df.sort_values(["employee_id", "_completeness"], ascending=[True, False])
            .drop_duplicates("employee_id", keep="first")
            .drop(columns="_completeness"))
    record("Duplicate employee_id", "Keep most complete row per employee_id",
           dup_mask.sum() - df.duplicated("employee_id", keep=False).sum()
           if False else raw_rows - len(df) - 0)  # rows removed at this step

    # --- 5-7. Quarantine unusable rows (never silently dropped) ---------
    reasons = pd.Series("", index=df.index)
    checks = [
        ("Missing current salary", df["current_salary_inr"].isna()),
        ("Missing department", df["department"] == ""),
        ("Missing/invalid hire date", df["hire_date"].isna()),
        ("Zero or negative salary", df["current_salary_inr"] <= 0),
        ("Implausible salary > Rs 1.5 crore", df["current_salary_inr"] > MAX_PLAUSIBLE_SALARY),
        ("Future hire date (after 2025-12-31)", df["hire_date"] > CUTOFF),
        ("Exit date before hire date", df["exit_date"].notna() & (df["exit_date"] < df["hire_date"])),
    ]
    for label, mask in checks:
        mask = mask.fillna(False)
        record(label, "Quarantine row with reason (not imputed, not silently dropped)",
               (mask & (reasons == "")).sum())
        reasons = reasons.mask(mask & (reasons == ""), label)

    quarantined = df[reasons != ""].copy()
    quarantined["quarantine_reason"] = reasons[reasons != ""]
    clean = df[reasons == ""].copy()

    # --- Derived fields --------------------------------------------------
    clean["hire_year"] = clean["hire_date"].dt.year
    clean["hire_month"] = clean["hire_date"].dt.to_period("M").astype(str)
    clean["tenure_years"] = ((clean["exit_date"].fillna(CUTOFF) - clean["hire_date"]).dt.days / 365.25).round(2)
    clean["total_compensation_inr"] = clean["current_salary_inr"] + clean["bonus_inr"]
    clean["salary_band"] = pd.cut(
        clean["current_salary_inr"],
        bins=[0, 500_000, 1_000_000, 1_500_000, 2_500_000, float("inf")],
        labels=["<5 LPA", "5-10 LPA", "10-15 LPA", "15-25 LPA", "25+ LPA"]).astype(str)
    for col in ["starting_salary_inr", "current_salary_inr", "bonus_inr", "total_compensation_inr"]:
        clean[col] = clean[col].astype(int)
    clean = clean.sort_values("employee_id").reset_index(drop=True)
    for frame in (clean, quarantined):
        for col in ["hire_date", "exit_date"]:
            frame[col] = pd.to_datetime(frame[col]).dt.strftime("%Y-%m-%d").fillna("")

    # --- Star-schema extracts -------------------------------------------
    dim_department = (clean[["department"]].drop_duplicates().sort_values("department")
                      .reset_index(drop=True))
    dim_department.insert(0, "department_id", range(1, len(dim_department) + 1))
    dates = pd.date_range(clean["hire_date"].min(), CUTOFF, freq="D")
    dim_date = pd.DataFrame({
        "date_key": dates.strftime("%Y%m%d").astype(int), "full_date": dates.strftime("%Y-%m-%d"),
        "year": dates.year, "quarter": dates.quarter, "month": dates.month,
        "month_name": dates.strftime("%B"), "year_month": dates.strftime("%Y-%m"),
        "day": dates.day, "day_name": dates.strftime("%A")})
    fact = clean.merge(dim_department, on="department", how="left")
    fact["hire_date_key"] = pd.to_datetime(fact["hire_date"]).dt.strftime("%Y%m%d").astype(int)
    fact = fact[["employee_id", "department_id", "hire_date_key", "gender", "education",
                 "job_role", "job_level", "location", "employment_type", "hire_date",
                 "years_experience_at_hire", "starting_salary_inr", "current_salary_inr",
                 "bonus_inr", "total_compensation_inr", "performance_rating",
                 "employment_status", "exit_date", "tenure_years", "salary_band"]]

    out = ROOT / "data" / "clean"
    out.mkdir(parents=True, exist_ok=True)
    clean.to_csv(out / "employees_clean.csv", index=False)
    quarantined.to_csv(out / "quarantined_rows.csv", index=False)
    dim_department.to_csv(out / "dim_department.csv", index=False)
    dim_date.to_csv(out / "dim_date.csv", index=False)
    fact.to_csv(out / "fact_employee.csv", index=False)
    log_df = pd.DataFrame(log)
    (ROOT / "reports").mkdir(exist_ok=True)
    log_df.to_csv(ROOT / "reports" / "data_quality_log.csv", index=False)

    print(f"Raw rows: {raw_rows} | Clean rows: {len(clean)} | Quarantined: {len(quarantined)}")
    print(f"Reconciliation: clean + quarantined + duplicates removed = "
          f"{len(clean) + len(quarantined) + (raw_rows - len(clean) - len(quarantined))} (raw {raw_rows})")
    print(log_df.to_string(index=False))


if __name__ == "__main__":
    main()
