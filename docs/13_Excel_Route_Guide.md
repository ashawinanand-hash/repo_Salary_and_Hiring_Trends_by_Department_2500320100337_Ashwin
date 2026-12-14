# P14 - Excel Route Guide

**Student:** Ashwin &nbsp;|&nbsp; **Roll No.:** 2500320100337 &nbsp;|&nbsp; **Course:** B.Tech 2nd Year, Data Analytics (ABES)
**Project 11:** Salary and Hiring Trends by Department &nbsp;|&nbsp; **Domain:** HR and Education
**Tools:** Python (pandas), Oracle SQL / SQLite, Power BI, Excel, Streamlit
**Data note:** Synthetic dataset (fixed seed 42, cut-off 2025-12-31). Real employee-level salary data is confidential and is not published, so no real person is represented. Every number in this project comes from the generated data and can be reproduced by running the scripts.


Workbook: `reports/Salary_Hiring_Dashboard.xlsx`, built by `src/05_excel_dashboard.py`.

## Sheets
| Sheet | Contents |
| --- | --- |
| Dashboard | KPI cells with live formulas, department salary chart, hiring trend chart, slicer and Power Query instructions |
| Dept_Summary | Pivot-style department table: employees, average/median salary, total payroll |
| Hiring_Trend | Hires and average starting salary by year, plus hires by month |
| Clean_Data | All 1,143 cleaned employees with filters |
| Data_Quality | Cleaning log: issue, rule applied, rows affected |

## Cross-check formulas (already in the Dashboard sheet)
- Total employees: `=COUNTA(Clean_Data!A2:A1144)`
- Average salary: `=ROUND(AVERAGE(Clean_Data!current_salary range),0)`
- Median salary: `=MEDIAN(Clean_Data!current_salary range)`
- Total payroll: `=SUM(Clean_Data!current_salary range)`
- Cross-check: Dept_Summary payroll total minus Dashboard payroll must equal 0.

## Power Query cleaning route (manual equivalent of P6)
Data > From Text/CSV > select `data/raw/employees_raw.csv` > Transform Data: remove duplicates on employee_id; Trim and Capitalise Each Word on department; Replace Values "HR" with "Human Resources" and "Data and Analytics" with "Data & Analytics"; change salary columns to Whole Number after replacing the rupee symbol and commas; filter hire_date on or before 2025-12-31; then Close & Load. Add slicers by converting Clean_Data to a Table (Ctrl+T) and choosing Insert > Slicer for department, job_level and hire_year.
