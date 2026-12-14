# Salary and Hiring Trends by Department

**Student:** Ashwin | **Roll No.:** 2500320100337 | **Course:** B.Tech 2nd Year, Data Analytics (ABES)
**Project 11** from the ABES Data Analyst Project List | **Domain:** HR and Education
**Tools:** Python (pandas), Oracle SQL / SQLite, Power BI, Excel, Streamlit

Data analytics project for analysing department-wise salary levels, salary bands, payroll cost and hiring trends, built step by step following the Complete Data Analytics Prompt Pack P1-P17. Each step is a separate commit in this repository.

> **Data note:** Real employee-level salary data is confidential and is not published, so this project uses a clearly labelled **synthetic dataset** (fixed seed 42, cut-off 2025-12-31) with documented injected data-quality problems. No real person is represented, and the numbers demonstrate method and interpretation - they are not market salary benchmarks.

## Problem
HR teams need one reliable view of how pay and hiring differ across departments, but raw HR exports contain duplicate IDs, inconsistent department names, mixed date formats and invalid salaries. This project cleans that data, models it as a star schema, and answers department pay and hiring questions through SQL, Python, Excel, Streamlit and Power BI routes.

## Key results
- Clean dataset: **1,143 employees** (903 active, 240 exited) across **9 departments**, from 1,215 raw rows (57 quarantined with reasons, 15 duplicates removed).
- Highest average salary: **Data & Analytics - ₹2,484,150 (24.84 LPA)**. Lowest: **Customer Support - ₹1,084,012 (10.84 LPA)**.
- Overall average salary **₹1,940,483 (19.40 LPA)**; median **₹1,350,000 (13.50 LPA)** - senior roles pull the mean up.
- Largest department: **Engineering (302 employees, 31.2% of payroll)**. Total annual payroll **₹2,217,972,222**, identical in Python and SQL.
- Hiring peaked in **2022 (243 hires)**; peak month **2022-03 (27 hires)**. Average starting salary rose from ₹1,458,820 (2019 cohort) to ₹1,794,379 (2025 cohort).
- All **11 automated tests pass**, including duplicate-ID, salary-tie (RANK vs DENSE_RANK), future-hire-date and Python-vs-SQL reconciliation checks.

![Average vs median salary by department](visualizations/01_avg_median_salary_by_department.png)

![Monthly hiring trend](visualizations/02_monthly_hiring_trend.png)

## Folder structure
```
.
|-- app.py                  # Streamlit dashboard (P11)
|-- config/                 # project configuration
|-- data/
|   |-- raw/                # generated raw data with injected quality issues
|   `-- clean/              # clean data, star-schema tables, quarantined rows
|-- diagrams/               # ER diagram and star schema (Mermaid)
|-- docs/                   # P1-P17 documents (Markdown, DOCX and PDF)
|-- notebook/               # Jupyter EDA notebook (P10)
|-- reports/
|   |-- power_bi/           # DAX measures and Power BI notes (P12-P13)
|   |-- sql_outputs/        # results of the 10 SQL queries (P8)
|   |-- kpis.json           # KPI values (P9)
|   |-- data_quality_log.csv
|   |-- test_results.csv
|   `-- Salary_Hiring_Dashboard.xlsx   # Excel dashboard (P14)
|-- sql/                    # SQLite + Oracle schema, queries, views, loader
|-- src/                    # 01 generate, 02 clean, 03 load+SQL, 04 analysis, 05 Excel
|-- tests/                  # automated pipeline tests (P15)
|-- visualizations/         # 6 charts (P9)
|-- README.md
`-- requirements.txt
```

## How to run (5 steps)
1. Install dependencies: `pip install -r requirements.txt`
2. Generate and clean the data: `python src/01_generate_data.py` then `python src/02_clean_data.py`
3. Build the database and run SQL: `python src/03_load_sqlite_and_run_queries.py`
4. Compute KPIs, charts and the Excel dashboard: `python src/04_analysis_charts.py` then `python src/05_excel_dashboard.py`
5. Verify and explore: `python tests/test_pipeline.py`, then `streamlit run app.py` or open `notebook/09_Exploratory_Data_Analysis.ipynb`

For Oracle, run `sql/schema_oracle.sql`, load the clean CSVs with `sql/load_oracle.ctl`, then run `sql/queries.sql` (Oracle date-function differences are marked in the file).
For Power BI, follow `docs/11_Power_BI_Model_Guide.md` and `docs/12_Power_BI_Report_Layout.md` and paste the measures from `reports/power_bi/DAX_measures.dax`; save the result as `reports/power_bi/Salary_Hiring_Trends.pbix`. The .pbix file itself can only be created inside Power BI Desktop.

## Step-by-step build (P1-P17)
| Step | Deliverable |
| --- | --- |
| P1 | Project definition: problem, objectives, business questions, KPIs |
| P2 | One-page synopsis with 6-week plan |
| P3 | Software Requirements Specification (FR/NFR) |
| P4 | Synthetic dataset design and generation script |
| P5 | Data dictionary (Markdown, DOCX, PDF, XLSX) |
| P6 | Cleaning script, clean/quarantine data, quality log |
| P7 | Star schema, ER diagram, SQLite + Oracle DDL |
| P8 | Database load, 10 SQL queries, views, query outputs |
| P9 | KPIs and 6 charts |
| P10 | Jupyter notebook and EDA report |
| P11 | Streamlit dashboard |
| P12 | Power BI model guide and DAX measures |
| P13 | Power BI 3-page report layout |
| P14 | Excel dashboard workbook |
| P15 | Automated tests (11/11 pass) |
| P16 | This README |
| P17 | Final report |

## Assumptions
Salaries are annual INR; current salary is at the 2025-12-31 cut-off (or at exit); one row is one employee; missing salaries are quarantined, never invented; salaries above ₹1.5 crore are treated as data-entry outliers.

## AI usage
AI assistance was used to draft code, documents and analysis following the supplied Prompt Pack P1-P17. All scripts were executed, outputs were verified against the data, and tests were run before committing. The student should be able to explain every script, query and number.

## Demo
Run `streamlit run app.py` for the interactive dashboard, open `reports/Salary_Hiring_Dashboard.xlsx` for the Excel dashboard, and see `docs/15_Final_Report.pdf` for the complete report. Add the demo video link here after recording: `<!-- demo video link -->`
