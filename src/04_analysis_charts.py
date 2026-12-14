"""
04_analysis_charts.py  (Prompt P9)
Compute KPIs on the cleaned data, save reports/kpis.json, and create
charts in visualizations/. Salary figures are annual INR; charts show
LPA (lakh per annum = INR 100,000) for readability.
Assumption: current_salary_inr is the salary at the 2025-12-31 cut-off
(for exited employees, salary at exit). Starting salary is at hire.

Run: python src/04_analysis_charts.py
"""
from pathlib import Path
import json
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
VIZ = ROOT / "visualizations"
LPA = 100_000
LEVEL_ORDER = ["Entry", "Associate", "Senior", "Lead", "Manager", "Director"]


def save(fig, name):
    fig.tight_layout()
    fig.savefig(VIZ / name, dpi=200)
    plt.close(fig)
    print("chart:", name)


def main():
    VIZ.mkdir(exist_ok=True)
    df = pd.read_csv(ROOT / "data/clean/employees_clean.csv", parse_dates=["hire_date"])
    active = df[df["employment_status"] == "Active"]

    dept = (df.groupby("department")
              .agg(employees=("employee_id", "count"),
                   avg_salary=("current_salary_inr", "mean"),
                   median_salary=("current_salary_inr", "median"),
                   payroll=("current_salary_inr", "sum"))
              .sort_values("avg_salary", ascending=False))
    yearly = (df.groupby("hire_year")
                .agg(hires=("employee_id", "count"),
                     avg_starting=("starting_salary_inr", "mean")))
    monthly = df.groupby("hire_month").size()
    monthly.index = pd.PeriodIndex(monthly.index, freq="M").to_timestamp()

    peak_month = monthly.idxmax()
    kpis = {
        "data_note": "Synthetic dataset (seed 42), cut-off 2025-12-31. See docs/04_Dataset_Research.md.",
        "total_employees_clean": int(len(df)),
        "active_employees": int(len(active)),
        "exited_employees": int(len(df) - len(active)),
        "attrition_rate_pct": round(100 * (len(df) - len(active)) / len(df), 1),
        "departments": int(df["department"].nunique()),
        "avg_current_salary_inr": int(round(df["current_salary_inr"].mean())),
        "median_current_salary_inr": int(df["current_salary_inr"].median()),
        "total_annual_payroll_inr": int(df["current_salary_inr"].sum()),
        "highest_avg_salary_department": dept.index[0],
        "highest_avg_salary_inr": int(round(dept["avg_salary"].iloc[0])),
        "lowest_avg_salary_department": dept.index[-1],
        "lowest_avg_salary_inr": int(round(dept["avg_salary"].iloc[-1])),
        "largest_department": dept["employees"].idxmax(),
        "largest_department_headcount": int(dept["employees"].max()),
        "peak_hiring_year": int(yearly["hires"].idxmax()),
        "peak_hiring_year_hires": int(yearly["hires"].max()),
        "peak_hiring_month": peak_month.strftime("%Y-%m"),
        "peak_hiring_month_hires": int(monthly.max()),
        "avg_starting_salary_2019_inr": int(round(yearly.loc[2019, "avg_starting"])),
        "avg_starting_salary_2025_inr": int(round(yearly.loc[2025, "avg_starting"])),
        "female_share_pct": round(100 * (df["gender"] == "Female").mean(), 1),
        "avg_salary_female_inr": int(round(df[df.gender == "Female"]["current_salary_inr"].mean())),
        "avg_salary_male_inr": int(round(df[df.gender == "Male"]["current_salary_inr"].mean())),
        "department_summary": {
            name: {"employees": int(r.employees),
                   "avg_salary_inr": int(round(r.avg_salary)),
                   "median_salary_inr": int(r.median_salary),
                   "payroll_share_pct": round(100 * r.payroll / dept["payroll"].sum(), 1)}
            for name, r in dept.iterrows()},
        "hiring_by_year": {int(y): {"hires": int(r.hires),
                                    "avg_starting_salary_inr": int(round(r.avg_starting))}
                           for y, r in yearly.iterrows()},
    }
    (ROOT / "reports/kpis.json").write_text(json.dumps(kpis, indent=2))
    dept.round(0).to_csv(ROOT / "reports/department_summary.csv")
    yearly.round(0).to_csv(ROOT / "reports/hiring_by_year.csv")
    print(json.dumps({k: v for k, v in kpis.items()
                      if not isinstance(v, dict)}, indent=2))

    # 1. Average vs median salary by department
    fig, ax = plt.subplots(figsize=(10, 5.5))
    x = range(len(dept))
    ax.bar([i - 0.2 for i in x], dept["avg_salary"] / LPA, 0.4, label="Average")
    ax.bar([i + 0.2 for i in x], dept["median_salary"] / LPA, 0.4, label="Median")
    ax.set_xticks(list(x)); ax.set_xticklabels(dept.index, rotation=30, ha="right")
    ax.set_ylabel("Current salary (LPA)"); ax.legend()
    ax.set_title("Average vs median salary by department")
    save(fig, "01_avg_median_salary_by_department.png")

    # 2. Monthly hiring trend
    fig, ax = plt.subplots(figsize=(11, 4.8))
    ax.plot(monthly.index, monthly.values, marker="o", ms=3)
    ax.plot(monthly.index, monthly.rolling(3).mean(), lw=2.5, label="3-month average")
    ax.set_ylabel("Hires per month"); ax.legend()
    ax.set_title("Hiring trend by month (2019-2025)")
    save(fig, "02_monthly_hiring_trend.png")

    # 3. Hires and average starting salary by year
    fig, ax = plt.subplots(figsize=(9, 5))
    ax.bar(yearly.index.astype(str), yearly["hires"], color="#4C78A8", label="Hires")
    ax.set_ylabel("Hires")
    ax2 = ax.twinx()
    ax2.plot(yearly.index.astype(str), yearly["avg_starting"] / LPA,
             color="#E45756", marker="o", lw=2.5, label="Avg starting salary (LPA)")
    ax2.set_ylabel("Avg starting salary (LPA)")
    ax.set_title("Hiring volume and average starting salary by hire year")
    save(fig, "03_hiring_and_starting_salary_by_year.png")

    # 4. Salary distribution by job level (box plot, outliers hidden for scale)
    fig, ax = plt.subplots(figsize=(9, 5.5))
    data = [df[df.job_level == lvl]["current_salary_inr"] / LPA for lvl in LEVEL_ORDER]
    ax.boxplot(data, labels=LEVEL_ORDER, showfliers=False)
    ax.set_ylabel("Current salary (LPA)")
    ax.set_title("Salary spread by job level (boxes = middle 50%)")
    save(fig, "04_salary_by_job_level.png")

    # 5. Salary-band mix by department (100% stacked)
    bands = ["<5 LPA", "5-10 LPA", "10-15 LPA", "15-25 LPA", "25+ LPA"]
    mix = (pd.crosstab(df["department"], df["salary_band"], normalize="index") * 100)
    mix = mix.reindex(columns=bands).loc[dept.index]
    fig, ax = plt.subplots(figsize=(10, 5.5))
    mix.plot(kind="bar", stacked=True, ax=ax)
    ax.set_ylabel("% of department"); ax.set_xlabel("")
    ax.legend(title="Salary band", ncols=5, loc="upper center", bbox_to_anchor=(0.5, -0.18))
    ax.set_title("Salary-band mix by department")
    save(fig, "05_salary_band_mix_by_department.png")

    # 6. Headcount share vs payroll share
    share = pd.DataFrame({
        "Headcount share %": 100 * dept["employees"] / dept["employees"].sum(),
        "Payroll share %": 100 * dept["payroll"] / dept["payroll"].sum()})
    fig, ax = plt.subplots(figsize=(10, 5.5))
    share.plot(kind="bar", ax=ax)
    ax.set_ylabel("% of company total"); ax.set_xlabel("")
    ax.set_title("Headcount share vs payroll-cost share by department")
    save(fig, "06_headcount_vs_payroll_share.png")


if __name__ == "__main__":
    main()
