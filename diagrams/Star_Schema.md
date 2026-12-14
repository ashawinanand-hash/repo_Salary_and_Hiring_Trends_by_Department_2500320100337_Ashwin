# Star Schema - Salary and Hiring Trends by Department

```mermaid
flowchart LR
    D[dim_department<br/>department_id PK<br/>department] --> F
    T[dim_date<br/>date_key PK<br/>full_date, year, quarter,<br/>month, year_month] --> F
    F[fact_employee<br/>employee_id PK<br/>department_id FK<br/>hire_date_key FK<br/>job_level, location, gender<br/>starting_salary_inr<br/>current_salary_inr<br/>bonus_inr, total_compensation_inr<br/>employment_status, tenure_years]
```

- Grain: one row per employee in `fact_employee`.
- Measures: starting_salary_inr, current_salary_inr, bonus_inr,
  total_compensation_inr, tenure_years, employee count.
- Main slicing dimensions: department and hire date (month/year).
- Other filter attributes kept on the fact table: job level, location,
  gender, education, employment type and employment status.
- Power BI: relate fact_employee[department_id] to
  dim_department[department_id] and fact_employee[hire_date_key] to
  dim_date[date_key], then mark dim_date as the date table.
