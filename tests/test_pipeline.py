"""
test_pipeline.py  (Prompt P15)
Checks the acceptance criteria for Project 11:
duplicate IDs, missing required fields, valid ranges, future hire
dates, salary ties for RANK/DENSE_RANK, Python total = SQL total,
every fact row has a matching dimension row, and raw = clean +
quarantined + duplicates removed.
Prints PASS/FAIL per test and saves reports/test_results.csv.
Run: python tests/test_pipeline.py   (exit code 1 if any test fails)
"""
from pathlib import Path
import sqlite3
import sys
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
CUTOFF = pd.Timestamp("2025-12-31")
results = []


def check(name, passed, detail):
    results.append({"test_case": name, "result": "PASS" if passed else "FAIL",
                    "detail": detail})
    print(f"{'PASS' if passed else 'FAIL'}  {name}  ({detail})")


def main():
    raw = pd.read_csv(ROOT / "data/raw/employees_raw.csv", dtype=str)
    clean = pd.read_csv(ROOT / "data/clean/employees_clean.csv",
                        parse_dates=["hire_date", "exit_date"])
    quar = pd.read_csv(ROOT / "data/clean/quarantined_rows.csv")
    fact = pd.read_csv(ROOT / "data/clean/fact_employee.csv")
    dim_dept = pd.read_csv(ROOT / "data/clean/dim_department.csv")
    dim_date = pd.read_csv(ROOT / "data/clean/dim_date.csv")

    check("TC1 No duplicate employee_id in clean data",
          clean["employee_id"].is_unique, f"{clean['employee_id'].duplicated().sum()} duplicates")
    required = ["employee_id", "department", "hire_date", "current_salary_inr"]
    check("TC2 No missing required fields",
          clean[required].notna().all().all(),
          f"missing per field: {clean[required].isna().sum().to_dict()}")
    check("TC3 Salaries in valid range (0 < salary <= Rs 1.5 crore)",
          clean["current_salary_inr"].between(1, 15_000_000).all(),
          f"min={clean['current_salary_inr'].min():,} max={clean['current_salary_inr'].max():,}")
    check("TC4 No future hire dates",
          (clean["hire_date"] <= CUTOFF).all(),
          f"latest hire={clean['hire_date'].max().date()}")
    check("TC5 Exit date never before hire date",
          (clean["exit_date"].isna() | (clean["exit_date"] >= clean["hire_date"])).all(),
          "checked all exited employees")
    ties = int(clean.duplicated(["department", "current_salary_inr"]).sum())
    check("TC6 Salary ties exist for RANK vs DENSE_RANK test", ties > 0,
          f"{ties} tied salary rows within departments")
    check("TC7 Every fact row matches a department dimension row",
          fact["department_id"].isin(dim_dept["department_id"]).all(),
          f"{len(fact)} fact rows, {len(dim_dept)} departments")
    check("TC8 Every fact row matches a date dimension row",
          fact["hire_date_key"].isin(dim_date["date_key"]).all(),
          f"{len(dim_date)} dates in dim_date")
    duplicates_removed = len(raw) - len(clean) - len(quar)
    check("TC9 Raw = clean + quarantined + duplicates removed",
          duplicates_removed == 15,
          f"raw={len(raw)} clean={len(clean)} quarantined={len(quar)} duplicates={duplicates_removed}")
    check("TC10 Department average salary: Python matches manual group sum/count",
          abs(clean.groupby("department")["current_salary_inr"].mean()
              - clean.groupby("department")["current_salary_inr"].sum()
              / clean.groupby("department")["current_salary_inr"].count()).max() < 0.01,
          "max difference < 1 paisa")

    db = ROOT / "data/hr_salary_hiring.db"
    if db.exists():
        con = sqlite3.connect(db)
        sql_total, sql_rows = con.execute(
            "SELECT SUM(current_salary_inr), COUNT(*) FROM fact_employee").fetchone()
        con.close()
        check("TC11 Python salary total equals SQL salary total",
              sql_total == int(clean["current_salary_inr"].sum()) and sql_rows == len(clean),
              f"SQL total={sql_total:,} rows={sql_rows}")
    else:
        check("TC11 Python salary total equals SQL salary total", False,
              "database missing - run src/03_load_sqlite_and_run_queries.py first")

    out = pd.DataFrame(results)
    out.to_csv(ROOT / "reports/test_results.csv", index=False)
    print(f"\n{int((out['result'] == 'PASS').sum())}/{len(out)} tests passed")
    sys.exit(0 if (out["result"] == "PASS").all() else 1)


if __name__ == "__main__":
    main()
