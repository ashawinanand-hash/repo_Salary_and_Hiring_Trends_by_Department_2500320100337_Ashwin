# P6 - Data Cleaning Report

**Student:** Ashwin &nbsp;|&nbsp; **Roll No.:** 2500320100337 &nbsp;|&nbsp; **Course:** B.Tech 2nd Year, Data Analytics (ABES)
**Project 11:** Salary and Hiring Trends by Department &nbsp;|&nbsp; **Domain:** HR and Education
**Tools:** Python (pandas), Oracle SQL / SQLite, Power BI, Excel, Streamlit
**Data note:** Synthetic dataset (fixed seed 42, cut-off 2025-12-31). Real employee-level salary data is confidential and is not published, so no real person is represented. Every number in this project comes from the generated data and can be reproduced by running the scripts.


`src/02_clean_data.py` reads `data/raw/employees_raw.csv` (1,215 rows), applies the rules below, and writes `data/clean/employees_clean.csv` (1,143 rows), `data/clean/quarantined_rows.csv` (57 rows with reasons) and `reports/data_quality_log.csv`. No row is silently dropped: 1,215 = 1,143 clean + 57 quarantined + 15 duplicates removed.

## Rules and rows affected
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

## Key decisions
- Missing salary, department or hire date are **not imputed**. A salary study must not invent salaries, so those rows are quarantined with a reason.
- Missing bonus is filled with 0 (no bonus recorded means no bonus paid), missing education with "Unknown", and missing performance rating with the department median.
- Duplicate employee IDs: the most complete row is kept. This handles both exact copies and conflicting copies.
- Salaries above ₹1.5 crore are treated as data-entry outliers and quarantined; the highest valid salary in the clean data is checked by the tests.
- Future hire dates after the 2025-12-31 cut-off and exit dates before the hire date are quarantined, matching the prescribed test cases.
