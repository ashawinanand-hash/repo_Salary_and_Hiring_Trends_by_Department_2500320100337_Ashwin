# P17 - Final Report: Salary and Hiring Trends by Department

**Student:** Ashwin &nbsp;|&nbsp; **Roll No.:** 2500320100337 &nbsp;|&nbsp; **Course:** B.Tech 2nd Year, Data Analytics (ABES)
**Project 11:** Salary and Hiring Trends by Department &nbsp;|&nbsp; **Domain:** HR and Education
**Tools:** Python (pandas), Oracle SQL / SQLite, Power BI, Excel, Streamlit
**Data note:** Synthetic dataset (fixed seed 42, cut-off 2025-12-31). Real employee-level salary data is confidential and is not published, so no real person is represented. Every number in this project comes from the generated data and can be reproduced by running the scripts.


## Abstract
This project analyses salary and hiring patterns across 9 departments using a reproducible pipeline in Python, SQL, Excel, Streamlit and Power BI. A synthetic dataset of 1,215 raw employee records was cleaned to 1,143 valid employees, modelled as a star schema, and queried with joins, grouping, CASE expressions and window functions. Data & Analytics has the highest average salary (24.84 LPA), Customer Support the lowest (10.84 LPA), hiring peaked in 2022, and Python and SQL payroll totals agree exactly. All 11 automated tests pass.

## Problem
Department-level pay and hiring information is usually scattered and dirty, with duplicates, inconsistent names, mixed date formats and invalid salaries. The project answers five questions: which departments pay most and least, how hiring changed over time, how salary bands are distributed, which departments drive payroll cost, and how salary and attrition vary by level, gender and department.

## Data and cleaning
Synthetic data (seed 42) was generated because real employee salary data is confidential; the method is identical to working on real HR exports. Cleaning standardised department and gender text, parsed mixed dates and currency salaries, filled safe missing values, removed 15 duplicate employee IDs and quarantined 57 unusable rows with written reasons. Raw rows reconcile exactly: 1,215 = 1,143 clean + 57 quarantined + 15 duplicates.

| issue | rule_applied | rows_affected |
| --- | --- | --- |
| Inconsistent department text | Trim, lower-case, map synonyms to canonical name | 60 |
| Inconsistent gender text | Map M/male->Male, F/female->Female | 50 |
| Mixed date formats | Parse DD/MM/YYYY and DD-Mon-YYYY to ISO date | 80 |
| Currency-formatted salary text | Strip rupee symbol and commas, cast to number | 50 |
| Missing bonus | Fill 0 (no bonus recorded = no bonus paid) | 25 |
| Missing education | Fill 'Unknown' | 20 |
| Missing performance rating | Fill with department median rating | 30 |
| Duplicate employee_id | Keep most complete row per employee_id | 15 |
| Missing current salary | Quarantine row with reason (not imputed, not silently dropped) | 20 |
| Missing department | Quarantine row with reason (not imputed, not silently dropped) | 10 |
| Missing/invalid hire date | Quarantine row with reason (not imputed, not silently dropped) | 0 |
| Zero or negative salary | Quarantine row with reason (not imputed, not silently dropped) | 8 |
| Implausible salary > Rs 1.5 crore | Quarantine row with reason (not imputed, not silently dropped) | 3 |
| Future hire date (after 2025-12-31) | Quarantine row with reason (not imputed, not silently dropped) | 12 |
| Exit date before hire date | Quarantine row with reason (not imputed, not silently dropped) | 4 |

## Design
A star schema with fact_employee (one row per employee) joined to dim_department and dim_date supports department and time slicing. The same schema is provided for SQLite (executed and verified) and Oracle (DDL plus SQL*Loader control file), with CHECK constraints, foreign keys and indexes.

## Implementation
Python scripts generate, clean, load, analyse and build the Excel dashboard (`src/01` to `src/05`). Ten SQL queries use JOIN, GROUP BY, CASE, RANK, DENSE_RANK and LAG. Outputs include KPI JSON, six charts, a Jupyter notebook, an Excel dashboard with live formulas, a Streamlit dashboard with filters, and Power BI model/report guides with DAX measures. The repository contains one commit for each step P1 to P17.

## Results
| Department | Employees | Avg salary (INR) | Median salary (INR) | Total payroll (INR) |
| --- | --- | --- | --- | --- |
| Data & Analytics | 134 | 2,484,150 | 1,625,000 | 332,876,111 |
| Engineering | 302 | 2,288,659 | 1,530,000 | 691,175,000 |
| Product | 98 | 2,260,918 | 1,745,000 | 221,570,000 |
| Finance | 97 | 2,023,351 | 1,250,000 | 196,265,000 |
| Sales | 164 | 1,751,623 | 1,282,500 | 287,266,111 |
| Human Resources | 62 | 1,656,855 | 1,145,000 | 102,725,000 |
| Operations | 104 | 1,500,962 | 1,152,500 | 156,100,000 |
| Marketing | 96 | 1,424,688 | 1,070,000 | 136,770,000 |
| Customer Support | 86 | 1,084,012 | 800,000 | 93,225,000 |

| Hire year | Hires | Avg starting salary (INR) |
| --- | --- | --- |
| 2019 | 89 | 1,458,820 |
| 2020 | 93 | 1,386,720 |
| 2021 | 201 | 1,485,572 |
| 2022 | 243 | 1,690,267 |
| 2023 | 152 | 1,464,605 |
| 2024 | 188 | 1,736,223 |
| 2025 | 177 | 1,794,379 |

Average current salary is 19.40 LPA and the median is 13.50 LPA; total annual payroll is ₹2,217,972,222. Engineering is the largest department (302 employees, 31.2% of payroll). Hiring peaked in 2022 with 243 hires and in 2022-03 as the peak month. Average starting salary rose from 14.59 LPA (2019 cohort) to 17.94 LPA (2025 cohort).

## Insights and recommendations
1. Always report median alongside average salary; senior roles pull the mean well above the typical employee.
2. Budget planning should focus first on Engineering and Data & Analytics, where headcount and pay levels combine to drive payroll.
3. Hiring plans should expect January and July peaks and avoid repeating the sharp 2022 surge followed by the 2023 dip without a workforce plan.
4. Investigate pay equity within department and job level, not from raw company-wide gender averages, which are distorted by composition.
5. Keep the quarantine-and-log cleaning process for real HR data; never silently drop or invent salary records.

## Testing
| test_case | result | detail |
| --- | --- | --- |
| TC1 No duplicate employee_id in clean data | PASS | 0 duplicates |
| TC2 No missing required fields | PASS | missing per field: {'employee_id': 0, 'department': 0, 'hire_date': 0, 'current_salary_inr': 0} |
| TC3 Salaries in valid range (0 < salary <= Rs 1.5 crore) | PASS | min=365,000 max=13,260,000 |
| TC4 No future hire dates | PASS | latest hire=2025-12-25 |
| TC5 Exit date never before hire date | PASS | checked all exited employees |
| TC6 Salary ties exist for RANK vs DENSE_RANK test | PASS | 169 tied salary rows within departments |
| TC7 Every fact row matches a department dimension row | PASS | 1143 fact rows, 9 departments |
| TC8 Every fact row matches a date dimension row | PASS | 2554 dates in dim_date |
| TC9 Raw = clean + quarantined + duplicates removed | PASS | raw=1215 clean=1143 quarantined=57 duplicates=15 |
| TC10 Department average salary: Python matches manual group sum/count | PASS | max difference < 1 paisa |
| TC11 Python salary total equals SQL salary total | PASS | SQL total=2,217,972,222 rows=1143 |

## Limitations
The data is synthetic, so department rankings reflect generation assumptions and must not be used as market benchmarks. Current salary for exited employees is salary at exit. The Power BI .pbix file must be built in Power BI Desktop using the supplied guide, as .pbix cannot be generated reliably outside Power BI Desktop. Oracle scripts are provided and documented; execution was verified on SQLite.

## Conclusion
The project meets the prescribed acceptance criteria for Project 11: department averages and salary ranks are correct including ties, the monthly hiring trend is shown, data issues are documented, and the same verified numbers are delivered through SQL, Python, Excel, Streamlit and Power BI routes.

## References
- ABES 2nd Year B.Tech Data Analyst Project List, Project 11: Salary and Hiring Trends by Department.
- Complete Data Analytics Prompt Pack P1-P17 supplied with the project.
- Reference project structure: Product Returns and Refund Analysis (GitHub, aprajitamall).
- Python pandas and matplotlib documentation; SQLite and Oracle SQL documentation; Microsoft Power BI and Excel documentation; Streamlit documentation.
