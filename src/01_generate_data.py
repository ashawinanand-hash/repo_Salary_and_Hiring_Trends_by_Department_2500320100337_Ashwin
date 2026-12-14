"""
01_generate_data.py
Generate a reproducible SYNTHETIC HR dataset for
"Salary and Hiring Trends by Department" (Project 11, ABES list).

Why synthetic? Real employee salary data is confidential and is not
published at employee level. This script therefore creates a realistic,
clearly-labelled synthetic dataset with a fixed seed, then injects
documented data-quality problems so the cleaning step (P6) has real
work to do: duplicate employee IDs, missing values, inconsistent
department/gender text, mixed date formats, currency-formatted
salaries, zero/negative/extreme salaries and future hire dates.

Output: data/raw/employees_raw.csv
Run:    python src/01_generate_data.py
"""
from pathlib import Path
import numpy as np
import pandas as pd

SEED = 42
N_EMPLOYEES = 1200
CUTOFF = pd.Timestamp("2025-12-31")          # analysis cut-off date
ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw" / "employees_raw.csv"

DEPARTMENTS = {
    # department: (hiring weight, salary multiplier, [job roles])
    "Engineering":      (0.28, 1.25, ["Software Engineer", "Backend Developer", "Frontend Developer", "DevOps Engineer", "QA Engineer"]),
    "Data & Analytics": (0.12, 1.30, ["Data Analyst", "Data Scientist", "BI Developer", "Analytics Manager"]),
    "Product":          (0.08, 1.35, ["Product Analyst", "Associate Product Manager", "Product Manager"]),
    "Sales":            (0.14, 1.00, ["Sales Executive", "Account Manager", "Business Development Manager"]),
    "Marketing":        (0.08, 0.95, ["Marketing Executive", "Content Strategist", "Digital Marketing Specialist"]),
    "Human Resources":  (0.05, 0.85, ["HR Executive", "Talent Acquisition Specialist", "HR Business Partner"]),
    "Finance":          (0.07, 1.05, ["Accounts Executive", "Financial Analyst", "Finance Manager"]),
    "Operations":       (0.10, 0.90, ["Operations Executive", "Process Analyst", "Operations Manager"]),
    "Customer Support": (0.08, 0.70, ["Support Associate", "Customer Success Executive", "Support Lead"]),
}
LEVELS = {  # job level: (share, median starting salary in INR, typical exp. years)
    "Entry":     (0.30,   450_000, (0, 1)),
    "Associate": (0.30,   750_000, (1, 3)),
    "Senior":    (0.22, 1_300_000, (3, 6)),
    "Lead":      (0.10, 1_900_000, (6, 9)),
    "Manager":   (0.06, 2_600_000, (8, 12)),
    "Director":  (0.02, 3_800_000, (12, 18)),
}
LOCATIONS = {"Noida": (0.22, 1.00), "Bengaluru": (0.26, 1.10), "Hyderabad": (0.16, 1.05),
             "Pune": (0.14, 1.02), "Mumbai": (0.10, 1.12), "Remote": (0.12, 0.98)}
YEARS = {2019: 0.08, 2020: 0.09, 2021: 0.16, 2022: 0.20, 2023: 0.14, 2024: 0.17, 2025: 0.16}
MONTH_W = np.array([1.25, 1.05, 1.10, 1.00, 0.95, 0.90, 1.20, 1.05, 1.00, 0.95, 0.85, 0.70])
MONTH_W = MONTH_W / MONTH_W.sum()
EDUCATION = ["B.Tech", "B.Sc", "B.Com", "BBA", "M.Tech", "MBA", "M.Sc", "MCA"]
EDU_W = [0.34, 0.12, 0.10, 0.08, 0.10, 0.12, 0.06, 0.08]


def pick(rng, mapping):
    keys = list(mapping)
    return rng.choice(keys, p=[mapping[k][0] for k in keys])


def generate(rng):
    rows = []
    for i in range(1, N_EMPLOYEES + 1):
        dept = pick(rng, DEPARTMENTS)
        level = pick(rng, LEVELS)
        location = pick(rng, LOCATIONS)
        year = int(rng.choice(list(YEARS), p=list(YEARS.values())))
        month = int(rng.choice(np.arange(1, 13), p=MONTH_W))
        day = int(rng.integers(1, 29))
        hire = pd.Timestamp(year=year, month=month, day=day)

        # Starting salary: level median x department x location x cohort
        # inflation (5.5%/yr after 2019) x experience premium x noise.
        # Rounded to the nearest 5,000 so genuine salary ties exist for
        # the RANK / DENSE_RANK test case.
        exp_lo, exp_hi = LEVELS[level][2]
        experience = int(rng.integers(exp_lo, exp_hi + 1))
        salary = (LEVELS[level][1] * DEPARTMENTS[dept][1] * LOCATIONS[location][1]
                  * (1.055 ** (year - 2019)) * (1 + 0.02 * experience)
                  * float(rng.lognormal(mean=0.0, sigma=0.14)))
        starting = int(round(salary / 5000) * 5000)

        tenure_years = max((CUTOFF - hire).days / 365.25, 0)
        exited = rng.random() < min(0.06 + 0.045 * tenure_years, 0.38)
        if exited and tenure_years > 0.4:
            exit_date = hire + pd.Timedelta(days=int(rng.integers(120, max(121, int(tenure_years * 365)))))
            exit_date = min(exit_date, CUTOFF)
            status = "Exited"
            served = (exit_date - hire).days / 365.25
        else:
            exit_date, status, served = pd.NaT, "Active", tenure_years
        # Current salary grows ~7% per year of service.
        current = int(round(starting * (1.07 ** served) / 5000) * 5000)

        female_p = {"Human Resources": 0.62, "Marketing": 0.52, "Customer Support": 0.48,
                    "Engineering": 0.30, "Data & Analytics": 0.38}.get(dept, 0.40)
        rows.append({
            "employee_id": f"EMP{i:04d}",
            "employee_name": f"Employee_{i:04d}",   # anonymised on purpose
            "gender": "Female" if rng.random() < female_p else "Male",
            "education": rng.choice(EDUCATION, p=EDU_W),
            "department": dept,
            "job_role": rng.choice(DEPARTMENTS[dept][2]),
            "job_level": level,
            "location": location,
            "employment_type": rng.choice(["Full-time", "Contract", "Intern"], p=[0.90, 0.08, 0.02]),
            "hire_date": hire.strftime("%Y-%m-%d"),
            "years_experience_at_hire": experience,
            "starting_salary_inr": starting,
            "current_salary_inr": current,
            "bonus_inr": int(round(current * rng.choice([0, 0.05, 0.08, 0.10, 0.15],
                                                        p=[0.18, 0.30, 0.27, 0.17, 0.08]))),
            "performance_rating": int(rng.choice([1, 2, 3, 4, 5], p=[0.04, 0.13, 0.42, 0.29, 0.12])),
            "employment_status": status,
            "exit_date": "" if pd.isna(exit_date) else exit_date.strftime("%Y-%m-%d"),
        })
    return pd.DataFrame(rows)


def inject_quality_issues(df, rng):
    """Inject documented problems. Counts are printed and later verified
    by the cleaning log - nothing here is hidden."""
    df = df.copy()
    idx = rng.permutation(len(df))
    take = lambda a, b: idx[a:b]  # noqa: E731 - disjoint slices of shuffled rows

    # 1) Inconsistent department text (case, spaces, synonyms)
    variants = {"Engineering": " engineering ", "Data & Analytics": "Data and Analytics",
                "Human Resources": "HR", "Customer Support": "customer support",
                "Finance": "FINANCE", "Sales": "Sales "}
    for j in take(0, 60):
        df.at[j, "department"] = variants.get(df.at[j, "department"], df.at[j, "department"].lower())
    # 2) Inconsistent gender text
    for j in take(60, 110):
        df.at[j, "gender"] = {"Male": rng.choice(["M", "male", "MALE"]),
                              "Female": rng.choice(["F", "female", "FEMALE"])}[df.at[j, "gender"]]
    # 3) Mixed hire-date formats
    for j in take(110, 190):
        d = pd.Timestamp(df.at[j, "hire_date"])
        df.at[j, "hire_date"] = d.strftime("%d/%m/%Y") if j % 2 else d.strftime("%d-%b-%Y")
    # Columns that will hold injected text/blank values must be object dtype,
    # otherwise pandas raises a FutureWarning (an error in future versions).
    for col in ["current_salary_inr", "performance_rating", "bonus_inr"]:
        df[col] = df[col].astype(object)
    # 4) Currency-formatted salaries, e.g. Rs 12,50,000 style text
    for j in take(190, 240):
        df.at[j, "current_salary_inr"] = f"₹{int(df.at[j, 'current_salary_inr']):,}"
    # 5) Missing values (salary / department / performance / education / bonus)
    df.loc[take(240, 260), "current_salary_inr"] = ""
    df.loc[take(260, 270), "department"] = ""
    df.loc[take(270, 300), "performance_rating"] = ""
    df.loc[take(300, 320), "education"] = ""
    df.loc[take(320, 345), "bonus_inr"] = ""
    # 6) Invalid salaries: zero, negative, extreme outlier
    df.loc[take(345, 349), "current_salary_inr"] = 0
    df.loc[take(349, 353), "current_salary_inr"] = -500000
    df.loc[take(353, 356), "current_salary_inr"] = 99_999_999
    # 7) Future hire dates (after the 2025-12-31 cut-off)
    for j in take(356, 368):
        df.at[j, "hire_date"] = f"{int(rng.integers(2026, 2028))}-{int(rng.integers(1, 13)):02d}-15"
    # 8) Exit date before hire date
    exited_rows = df.index[df["employment_status"] == "Exited"][:5]
    for j in exited_rows:
        df.at[j, "exit_date"] = (pd.Timestamp(df.at[j, "hire_date"], errors="coerce")
                                 if False else pd.Timestamp("2018-01-15")).strftime("%Y-%m-%d")
    # 9) Duplicate employee IDs: 10 exact copies + 5 conflicting copies
    exact = df.iloc[take(400, 410)]
    conflicting = df.iloc[take(410, 415)].copy()
    conflicting["current_salary_inr"] = 1_111_111
    df = pd.concat([df, exact, conflicting], ignore_index=True)
    return df.sample(frac=1, random_state=SEED).reset_index(drop=True)


def main():
    rng = np.random.default_rng(SEED)
    clean_truth = generate(rng)
    raw = inject_quality_issues(clean_truth, rng)
    RAW.parent.mkdir(parents=True, exist_ok=True)
    raw.to_csv(RAW, index=False)
    print(f"Wrote {RAW}  rows={len(raw)}  columns={len(raw.columns)}")
    print("Injected: 60 dept-text, 50 gender-text, 80 mixed dates, 50 currency salaries,")
    print("20 missing salary, 10 missing dept, 30 missing rating, 20 missing education,")
    print("25 missing bonus, 4 zero + 4 negative + 3 extreme salaries, 12 future hires,")
    print("5 exit-before-hire, 15 duplicate employee IDs (10 exact, 5 conflicting).")


if __name__ == "__main__":
    main()
