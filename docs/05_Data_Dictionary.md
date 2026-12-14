# P5 - Data Dictionary

**Student:** Ashwin &nbsp;|&nbsp; **Roll No.:** 2500320100337 &nbsp;|&nbsp; **Course:** B.Tech 2nd Year, Data Analytics (ABES)
**Project 11:** Salary and Hiring Trends by Department &nbsp;|&nbsp; **Domain:** HR and Education
**Tools:** Python (pandas), Oracle SQL / SQLite, Power BI, Excel, Streamlit
**Data note:** Synthetic dataset (fixed seed 42, cut-off 2025-12-31). Real employee-level salary data is confidential and is not published, so no real person is represented. Every number in this project comes from the generated data and can be reproduced by running the scripts.


The same dictionary is available as `docs/Data_Dictionary.xlsx` for pasting into Excel or a report.

| Table | Column | Type | Description | Example |
| --- | --- | --- | --- | --- |
| employees_clean / fact_employee | employee_id | TEXT | Unique employee identifier (primary key) | EMP0001 |
| employees_clean / fact_employee | employee_name | TEXT | Anonymised employee label | Employee_0001 |
| employees_clean / fact_employee | gender | TEXT | Male or Female after standardisation | Female |
| employees_clean / fact_employee | education | TEXT | Highest education; Unknown if missing | B.Tech |
| employees_clean / fact_employee | department | TEXT | Canonical department name | Engineering |
| employees_clean / fact_employee | job_role | TEXT | Job role within the department | Data Analyst |
| employees_clean / fact_employee | job_level | TEXT | Entry, Associate, Senior, Lead, Manager or Director | Senior |
| employees_clean / fact_employee | location | TEXT | Work location | Bengaluru |
| employees_clean / fact_employee | employment_type | TEXT | Full-time, Contract or Intern | Full-time |
| employees_clean / fact_employee | hire_date | DATE | Date of joining (ISO format after cleaning) | 2022-03-15 |
| employees_clean / fact_employee | years_experience_at_hire | INTEGER | Experience in years when hired | 3 |
| employees_clean / fact_employee | starting_salary_inr | INTEGER | Annual salary at hire, INR | 1200000 |
| employees_clean / fact_employee | current_salary_inr | INTEGER | Annual salary at 2025-12-31 cut-off or exit, INR | 1500000 |
| employees_clean / fact_employee | bonus_inr | INTEGER | Annual bonus, INR (0 if none recorded) | 120000 |
| employees_clean / fact_employee | performance_rating | INTEGER | Rating from 1 to 5 | 4 |
| employees_clean / fact_employee | employment_status | TEXT | Active or Exited | Active |
| employees_clean / fact_employee | exit_date | DATE | Leaving date; blank if active | 2024-06-30 |
| employees_clean / fact_employee | hire_year | INTEGER | Derived: year of hire_date | 2022 |
| employees_clean / fact_employee | hire_month | TEXT | Derived: YYYY-MM of hire_date | 2022-03 |
| employees_clean / fact_employee | tenure_years | REAL | Derived: years from hire to exit/cut-off | 3.79 |
| employees_clean / fact_employee | total_compensation_inr | INTEGER | Derived: current salary + bonus | 1620000 |
| employees_clean / fact_employee | salary_band | TEXT | Derived band: <5, 5-10, 10-15, 15-25, 25+ LPA | 15-25 LPA |

## Dimension tables
| Table | Column | Type | Description | Example |
| --- | --- | --- | --- | --- |
| dim_department | department_id | INTEGER | Department key | 1 |
| dim_department | department | TEXT | Department name | Engineering |
| dim_date | date_key | INTEGER | Date key YYYYMMDD | 20220315 |
| dim_date | full_date | DATE | Calendar date | 2022-03-15 |
| dim_date | year / quarter / month | INTEGER | Calendar parts | 2022 / 1 / 3 |
| dim_date | month_name / day_name | TEXT | Calendar names | March / Tuesday |
| dim_date | year_month | TEXT | YYYY-MM grouping key | 2022-03 |
