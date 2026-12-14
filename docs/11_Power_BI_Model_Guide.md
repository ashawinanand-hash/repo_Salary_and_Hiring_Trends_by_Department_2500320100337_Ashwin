# P12 - Power BI Model Guide (Click by Click)

**Student:** Ashwin &nbsp;|&nbsp; **Roll No.:** 2500320100337 &nbsp;|&nbsp; **Course:** B.Tech 2nd Year, Data Analytics (ABES)
**Project 11:** Salary and Hiring Trends by Department &nbsp;|&nbsp; **Domain:** HR and Education
**Tools:** Python (pandas), Oracle SQL / SQLite, Power BI, Excel, Streamlit
**Data note:** Synthetic dataset (fixed seed 42, cut-off 2025-12-31). Real employee-level salary data is confidential and is not published, so no real person is represented. Every number in this project comes from the generated data and can be reproduced by running the scripts.


> The .pbix file must be created in Power BI Desktop (Windows). This guide plus `reports/power_bi/DAX_measures.dax` contains everything needed; the data files are ready to load. Save the finished file as `reports/Salary_Hiring_Trends.pbix`.

## Load the data
1. Open Power BI Desktop, choose **Get Data > Text/CSV**.
2. Load `data/clean/fact_employee.csv`, `data/clean/dim_department.csv` and `data/clean/dim_date.csv` one by one. In each preview, click **Transform Data** and check types: salary and bonus columns as Whole Number, hire_date and exit_date as Date, then **Close & Apply**.
3. Alternatively load `data/clean/employees_clean.csv` as a single flat table for a simpler first version.

## Relationships (star schema)
1. Open **Model view**.
2. Drag `fact_employee[department_id]` onto `dim_department[department_id]` (many-to-one, single direction from dimension to fact).
3. Drag `fact_employee[hire_date_key]` onto `dim_date[date_key]` (many-to-one).
4. Select `dim_date`, then **Table tools > Mark as Date Table** and choose `full_date`.
5. Hide the key columns in the fact table (right-click > Hide in report view) so report builders use department and date names.

## DAX measures
Create each measure from `reports/power_bi/DAX_measures.dax` with **Modeling > New Measure**. The file explains every measure in one line: Total Employees, Active Employees, Avg Salary, Median Salary, Total Payroll, Payroll Share %, Hires, Attrition Rate %, Avg Starting Salary and Female Share %.
