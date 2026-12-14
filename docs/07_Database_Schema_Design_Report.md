# P7 - Database Schema Design (Star Schema)

**Student:** Ashwin &nbsp;|&nbsp; **Roll No.:** 2500320100337 &nbsp;|&nbsp; **Course:** B.Tech 2nd Year, Data Analytics (ABES)
**Project 11:** Salary and Hiring Trends by Department &nbsp;|&nbsp; **Domain:** HR and Education
**Tools:** Python (pandas), Oracle SQL / SQLite, Power BI, Excel, Streamlit
**Data note:** Synthetic dataset (fixed seed 42, cut-off 2025-12-31). Real employee-level salary data is confidential and is not published, so no real person is represented. Every number in this project comes from the generated data and can be reproduced by running the scripts.


## Star schema
The fact table `fact_employee` holds one row per employee with salary and bonus measures. It joins to `dim_department` (department_id) and `dim_date` (hire_date_key). Department and hire date are the two main slicing dimensions for this project; job level, location, gender and employment status are kept as attributes on the fact table because they are low-cardinality and are used mainly for filtering and grouping.

```
dim_department (department_id PK, department)
        |
        | 1:N
fact_employee (employee_id PK, department_id FK, hire_date_key FK,
               gender, education, job_role, job_level, location,
               employment_type, hire_date, years_experience_at_hire,
               starting_salary_inr, current_salary_inr, bonus_inr,
               total_compensation_inr, performance_rating,
               employment_status, exit_date, tenure_years, salary_band)
        |
        | N:1
dim_date (date_key PK, full_date, year, quarter, month, month_name,
          year_month, day, day_name)
```

See `diagrams/ER_Diagram.md` and `diagrams/Star_Schema.md` for Mermaid diagrams that can be rendered on GitHub or redrawn in draw.io.

## Integrity rules
Primary keys on all tables; foreign keys from fact to both dimensions; CHECK constraints for gender, job level, employment status, positive salary, salary not above ₹1.5 crore, performance rating 1-5, and exit_date not before hire_date; indexes on department_id, hire_date_key and job_level.

## SQLite and Oracle
`sql/schema_sqlite.sql` is executed and verified in this project. `sql/schema_oracle.sql` contains the same design for Oracle: NUMBER and VARCHAR2 types, a real DATE type, and a PL/SQL block instead of DROP TABLE IF EXISTS. Data is loaded into Oracle with SQL*Loader (`sql/load_oracle.ctl`) or SQL Developer import, dimensions first, then the fact table.
