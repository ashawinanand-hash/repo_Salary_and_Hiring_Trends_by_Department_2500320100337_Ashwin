# P8 - SQL Analysis Report

**Student:** Ashwin &nbsp;|&nbsp; **Roll No.:** 2500320100337 &nbsp;|&nbsp; **Course:** B.Tech 2nd Year, Data Analytics (ABES)
**Project 11:** Salary and Hiring Trends by Department &nbsp;|&nbsp; **Domain:** HR and Education
**Tools:** Python (pandas), Oracle SQL / SQLite, Power BI, Excel, Streamlit
**Data note:** Synthetic dataset (fixed seed 42, cut-off 2025-12-31). Real employee-level salary data is confidential and is not published, so no real person is represented. Every number in this project comes from the generated data and can be reproduced by running the scripts.


`src/03_load_sqlite_and_run_queries.py` builds `data/hr_salary_hiring.db` from `sql/schema_sqlite.sql`, loads the cleaned CSVs, creates the views in `sql/views.sql`, runs all 10 queries in `sql/queries.sql` and saves results to `reports/sql_outputs/`. SQL total payroll equals the Python/CSV total exactly: ₹2,217,972,222.

## Queries
| Query | Business question | SQL techniques |
| --- | --- | --- |
| Q1 | Headcount and average/min/max salary by department | JOIN, GROUP BY |
| Q2 | Salary rank of every employee inside their department | RANK, DENSE_RANK |
| Q3 | Top 5 highest-paid employees per department | Window function + filter |
| Q4 | Monthly hiring trend with month-on-month change | LAG, cumulative SUM |
| Q5 | Hiring and average starting salary by year and department | GROUP BY |
| Q6 | Salary-band distribution by department | CASE |
| Q7 | Average salary by job level and department | GROUP BY, CASE ordering |
| Q8 | Average salary by gender within department | GROUP BY |
| Q9 | Attrition rate and exited tenure by department | Conditional aggregation |
| Q10 | Payroll share vs headcount share by department | Subqueries |

## RANK versus DENSE_RANK (prescribed test case)
Salaries are rounded to the nearest ₹5,000, so tied salaries inside a department are common (169 tied rows). RANK gives tied employees the same rank and then skips numbers (1, 2, 2, 4), while DENSE_RANK does not skip (1, 2, 2, 3). Q2 shows both side by side so the difference can be verified directly.

## Headline SQL result (Q1)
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
