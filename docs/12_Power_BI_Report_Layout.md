# P13 - Power BI Report Layout (3 Pages)

**Student:** Ashwin &nbsp;|&nbsp; **Roll No.:** 2500320100337 &nbsp;|&nbsp; **Course:** B.Tech 2nd Year, Data Analytics (ABES)
**Project 11:** Salary and Hiring Trends by Department &nbsp;|&nbsp; **Domain:** HR and Education
**Tools:** Python (pandas), Oracle SQL / SQLite, Power BI, Excel, Streamlit
**Data note:** Synthetic dataset (fixed seed 42, cut-off 2025-12-31). Real employee-level salary data is confidential and is not published, so no real person is represented. Every number in this project comes from the generated data and can be reproduced by running the scripts.


Save as `reports/Salary_Hiring_Trends.pbix` after building in Power BI Desktop.

## Page 1 - Overview
- KPI cards: Total Employees, Avg Salary, Median Salary, Total Payroll, Attrition Rate %.
- Bar chart: average salary by department.
- Line chart: hires by year-month (dim_date[year_month]).
- Slicers: department, job_level, hire year, employment_status.

## Page 2 - Department Deep Dive
- Table: department, employees, avg salary, median salary, payroll share %.
- 100% stacked bar: salary-band mix by department.
- Bar chart: headcount share vs payroll share by department.
- Drill-through: right-click a department bar and drill through to Page 3 filtered to that department (add department to the drill-through well on Page 3).

## Page 3 - Hiring and People
- Column chart: hires by hire year with average starting salary as a line (combo chart).
- Bar chart: average salary by job level.
- Bar chart: average salary by gender within department (read together with job-level mix).
- Table: top 5 highest-paid employees in the selected department (employee_id, job_level, current_salary_inr).

## Formatting tips
Use one accent colour for salary, a second for hiring, and grey for totals. Format salary measures in INR with no decimals, or divide by 100000 and label LPA. Keep slicers in the same position on every page and sync them (View > Sync slicers). Add a text box on Page 1: "Synthetic data, cut-off 2025-12-31 - method demonstration, not market benchmarks."
