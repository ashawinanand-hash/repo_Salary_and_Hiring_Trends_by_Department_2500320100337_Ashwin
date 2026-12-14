# P4 - Dataset Research and Design

**Student:** Ashwin &nbsp;|&nbsp; **Roll No.:** 2500320100337 &nbsp;|&nbsp; **Course:** B.Tech 2nd Year, Data Analytics (ABES)
**Project 11:** Salary and Hiring Trends by Department &nbsp;|&nbsp; **Domain:** HR and Education
**Tools:** Python (pandas), Oracle SQL / SQLite, Power BI, Excel, Streamlit
**Data note:** Synthetic dataset (fixed seed 42, cut-off 2025-12-31). Real employee-level salary data is confidential and is not published, so no real person is represented. Every number in this project comes from the generated data and can be reproduced by running the scripts.


## Why a synthetic dataset?
Employee-level salary data is confidential. Public HR datasets either hide salary, use another country's currency and job structure, or do not contain a clean hire-date series for department hiring trends. A synthetic dataset with a fixed seed is therefore the honest and reproducible choice for this project: the method is identical to working on real HR data, but no real person is exposed and every result can be regenerated.

## Design
`src/01_generate_data.py` (seed 42) generates 1,200 employees hired from 2019 to 2025 across 9 departments (Engineering, Data & Analytics, Product, Sales, Marketing, Human Resources, Finance, Operations, Customer Support), 6 job levels (Entry to Director) and 6 locations. Starting salary depends on job level, department, location, hire-year inflation, experience and random variation, rounded to the nearest ₹5,000 so genuine salary ties exist for the RANK/DENSE_RANK test. Current salary grows with years of service. Hiring volume rises to a 2022 peak, dips in 2023 and recovers, with January and July seasonal peaks.

## Tables
| Table | Rows | Grain |
| --- | --- | --- |
| data/raw/employees_raw.csv | 1,215 | One row per raw record, including duplicates |
| data/clean/employees_clean.csv | 1,143 | One row per valid employee |
| data/clean/fact_employee.csv | 1,143 | One row per employee (fact) |
| data/clean/dim_department.csv | 9 | One row per department |
| data/clean/dim_date.csv | 2,554 | One row per calendar date, 2019-2025 |
| data/clean/quarantined_rows.csv | 57 | One row per rejected record, with reason |

## Injected data-quality problems (documented, not hidden)
60 inconsistent department texts, 50 inconsistent gender texts, 80 mixed date formats, 50 currency-formatted salaries, 20 missing salaries, 10 missing departments, 30 missing performance ratings, 20 missing education values, 25 missing bonuses, 4 zero and 4 negative salaries, 3 extreme salaries, 12 future hire dates, 5 exit-before-hire dates, and 15 duplicate employee IDs (10 exact, 5 conflicting). These match the prescribed test cases for Project 11: duplicate employee IDs, ties in salary and future hire dates.

## Limitations
Patterns in the results partly reflect the generation rules (for example, department salary multipliers), so the findings demonstrate method and interpretation; they must not be quoted as real market salary benchmarks.
