# P1 - Project Definition: Salary and Hiring Trends by Department

**Student:** Ashwin &nbsp;|&nbsp; **Roll No.:** 2500320100337 &nbsp;|&nbsp; **Course:** B.Tech 2nd Year, Data Analytics (ABES)
**Project 11:** Salary and Hiring Trends by Department &nbsp;|&nbsp; **Domain:** HR and Education
**Tools:** Python (pandas), Oracle SQL / SQLite, Power BI, Excel, Streamlit
**Data note:** Synthetic dataset (fixed seed 42, cut-off 2025-12-31). Real employee-level salary data is confidential and is not published, so no real person is represented. Every number in this project comes from the generated data and can be reproduced by running the scripts.


## Problem statement
Organisations often cannot see, in one place, how pay and hiring differ across departments, so salary budgets and hiring plans are made on partial information. This project builds a reproducible data-analytics pipeline that cleans employee salary and hiring data, models it in a star schema, and answers department-level pay and hiring questions with Python, SQL and dashboards. The result helps HR compare department pay levels, spot hiring peaks, and check data quality before any decision is taken.

## Measurable objectives
1. Produce a clean employee dataset in which duplicate employee IDs, future hire dates and invalid salaries are removed or quarantined with a written reason, and raw rows reconcile exactly as raw = clean + quarantined + duplicates removed.
2. Calculate average and median current salary for all 9 departments and rank employees within each department using RANK and DENSE_RANK, correctly handling tied salaries.
3. Show the hiring trend by month and by year for 2019-2025, including month-on-month change using the LAG window function.
4. Verify that Python totals and SQL totals for total payroll agree exactly (₹2,217,972,222), and that all 11 pipeline tests pass.
5. Deliver the same answers through four routes: SQL queries, Python charts, an Excel dashboard and a Streamlit app, plus a click-by-click Power BI build guide with DAX measures.

## Five business questions
1. Which departments pay the highest and lowest average and median salaries, and how large is the gap?
2. How has hiring changed by month and year, and which period had peak hiring?
3. How are employees distributed across salary bands in each department?
4. What share of total payroll cost does each department account for, compared with its share of headcount?
5. How do salary and attrition differ by job level, gender and department, and what should HR investigate further?

## Key performance indicators (KPIs)
| KPI | Definition |
| --- | --- |
| Average / median salary by department | Mean and median of current_salary_inr grouped by department |
| Hires by month / year | Count of employees grouped by hire month and hire year |
| Payroll share % | Department salary total divided by company salary total x 100 |
| Salary band mix | Share of a department in each band: <5, 5-10, 10-15, 15-25, 25+ LPA |
| Attrition rate % | Exited employees divided by all employees in the department x 100 |
| Average starting salary by cohort | Mean starting_salary_inr grouped by hire year |
