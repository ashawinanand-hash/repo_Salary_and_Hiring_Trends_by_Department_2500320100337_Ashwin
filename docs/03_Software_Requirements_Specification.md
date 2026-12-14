# P3 - Software Requirements Specification (SRS)

**Student:** Ashwin &nbsp;|&nbsp; **Roll No.:** 2500320100337 &nbsp;|&nbsp; **Course:** B.Tech 2nd Year, Data Analytics (ABES)
**Project 11:** Salary and Hiring Trends by Department &nbsp;|&nbsp; **Domain:** HR and Education
**Tools:** Python (pandas), Oracle SQL / SQLite, Power BI, Excel, Streamlit
**Data note:** Synthetic dataset (fixed seed 42, cut-off 2025-12-31). Real employee-level salary data is confidential and is not published, so no real person is represented. Every number in this project comes from the generated data and can be reproduced by running the scripts.


## 1. Introduction
This SRS defines the requirements for a data-analytics project that analyses salary and hiring trends by department. It covers data generation, cleaning, database modelling, SQL analysis, visualisation, dashboards, testing and documentation.

## 2. Overall description
**Users:** HR analysts and managers (consumers of insights), the student/developer (builder), and faculty evaluators (verification).
**Assumptions:** salaries are annual INR; current salary is the salary at the 2025-12-31 cut-off (or at exit); one row represents one employee; department and job level are the main comparison dimensions.
**Constraints:** real salary data is confidential, so synthetic data is used; the .pbix file requires Power BI Desktop on Windows; Oracle scripts are provided and the same logic is executed and verified on SQLite.

## 3. Functional requirements
| ID | Requirement | Priority |
| --- | --- | --- |
| FR1 | Generate a reproducible synthetic raw dataset with a fixed seed and documented injected quality issues | High |
| FR2 | Clean text, dates and currency values; log rows affected by every rule | High |
| FR3 | Quarantine unusable rows with reasons instead of silently dropping them | High |
| FR4 | Build a star schema (fact_employee, dim_department, dim_date) in SQLite and Oracle DDL | High |
| FR5 | Answer 10 business questions in SQL using JOIN, GROUP BY, CASE, RANK, DENSE_RANK and LAG | High |
| FR6 | Compute KPIs in Python and save them to reports/kpis.json with 6 charts | High |
| FR7 | Provide a Jupyter notebook explaining each analysis step | Medium |
| FR8 | Provide a filterable Streamlit dashboard with 4 KPI cards and 3 charts | Medium |
| FR9 | Provide Power BI model steps, DAX measures and a 3-page report layout | Medium |
| FR10 | Provide an Excel dashboard workbook with formulas and cross-checks | Medium |
| FR11 | Run automated tests and save reports/test_results.csv | High |
| FR12 | Document the project in a README and final report; commit each step P1-P17 to GitHub | High |

## 4. Non-functional requirements
| ID | Requirement | How it is measured |
| --- | --- | --- |
| NFR1 | Reproducibility | Re-running scripts 01-05 with seed 42 recreates identical outputs |
| NFR2 | Accuracy | Python payroll total equals SQL payroll total exactly |
| NFR3 | Data-quality transparency | Every cleaning rule reports rows affected; raw reconciles to clean + quarantined + duplicates |
| NFR4 | Readability | Charts have titles and axis labels; salaries shown in INR and LPA |
| NFR5 | Portability | SQL logic runs on SQLite and Oracle differences are documented |
| NFR6 | Privacy | No real person or real salary is used; employee names are anonymised IDs |

## 5. Data requirements
Raw table: 1,215 rows, 17 columns (see data dictionary). Clean table: 1,143 rows with derived hire_year, hire_month, tenure_years, total_compensation_inr and salary_band. Required fields employee_id, department, hire_date and current_salary_inr must be present and valid in the clean data.

## 6. Acceptance criteria (from the prescribed project list)
- Department average salaries and salary ranks are correct, including tied salaries.
- Hiring trend by month is shown.
- Duplicate employee IDs, salary ties and future hire dates are handled and documented.
- At least 5 KPIs, department/job-level/hire-year slicers or filters, and drill-down views are available across the dashboards.
- All 11 tests in tests/test_pipeline.py pass.
