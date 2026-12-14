# P15 - Testing Report

**Student:** Ashwin &nbsp;|&nbsp; **Roll No.:** 2500320100337 &nbsp;|&nbsp; **Course:** B.Tech 2nd Year, Data Analytics (ABES)
**Project 11:** Salary and Hiring Trends by Department &nbsp;|&nbsp; **Domain:** HR and Education
**Tools:** Python (pandas), Oracle SQL / SQLite, Power BI, Excel, Streamlit
**Data note:** Synthetic dataset (fixed seed 42, cut-off 2025-12-31). Real employee-level salary data is confidential and is not published, so no real person is represented. Every number in this project comes from the generated data and can be reproduced by running the scripts.


Test script: `tests/test_pipeline.py`. Results: `reports/test_results.csv`. Run with `python tests/test_pipeline.py`; the script exits with code 1 if any test fails.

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

All 11 tests pass. The tests directly cover the prescribed acceptance criteria for Project 11: duplicate employee IDs (TC1, TC9), ties in salary for RANK/DENSE_RANK (TC6), future hire dates (TC4), correct department averages (TC10) and Python-to-SQL reconciliation (TC11).
