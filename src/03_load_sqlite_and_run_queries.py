"""
03_load_sqlite_and_run_queries.py  (Prompt P8)
Build data/hr_salary_hiring.db from sql/schema_sqlite.sql, load the
cleaned CSVs, create the views, run every query in sql/queries.sql
and save each result to reports/sql_outputs/Qn_*.csv.

Run: python src/03_load_sqlite_and_run_queries.py
"""
from pathlib import Path
import re
import sqlite3
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DB = ROOT / "data" / "hr_salary_hiring.db"
OUT = ROOT / "reports" / "sql_outputs"


def main():
    if DB.exists():
        DB.unlink()
    con = sqlite3.connect(DB)
    con.executescript((ROOT / "sql/schema_sqlite.sql").read_text())

    for table, csv in [("dim_department", "dim_department.csv"),
                       ("dim_date", "dim_date.csv"),
                       ("fact_employee", "fact_employee.csv")]:
        df = pd.read_csv(ROOT / "data/clean" / csv)
        if "exit_date" in df:
            df["exit_date"] = df["exit_date"].replace("", None)
        df.to_sql(table, con, if_exists="append", index=False)
        print(f"Loaded {table}: {len(df)} rows")

    con.executescript((ROOT / "sql/views.sql").read_text())
    con.commit()

    # Split queries.sql on "-- Qn:" markers and run each query.
    text = (ROOT / "sql/queries.sql").read_text()
    parts = re.split(r"(?m)^-- (Q\d+):", text)
    OUT.mkdir(parents=True, exist_ok=True)
    for i in range(1, len(parts), 2):
        name, body = parts[i], parts[i + 1]
        body = body.split("\n", 1)[1]  # drop the query title on the marker line
        sql = "\n".join(l for l in body.splitlines()
                        if not l.strip().startswith("--")).strip()
        result = pd.read_sql_query(sql, con)
        path = OUT / f"{name}_result.csv"
        result.to_csv(path, index=False)
        print(f"{name}: {len(result)} rows -> {path.relative_to(ROOT)}")

    # Reconciliation: SQL totals must match the cleaned CSV exactly.
    sql_total = con.execute("SELECT SUM(current_salary_inr) FROM fact_employee").fetchone()[0]
    csv_total = pd.read_csv(ROOT / "data/clean/employees_clean.csv")["current_salary_inr"].sum()
    print(f"Total current salary  SQL={sql_total:,}  CSV={csv_total:,}  match={sql_total == csv_total}")
    con.close()


if __name__ == "__main__":
    main()
