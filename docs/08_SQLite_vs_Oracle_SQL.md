# SQLite versus Oracle SQL - Differences Used in This Project

**Student:** Ashwin &nbsp;|&nbsp; **Roll No.:** 2500320100337 &nbsp;|&nbsp; **Course:** B.Tech 2nd Year, Data Analytics (ABES)
**Project 11:** Salary and Hiring Trends by Department &nbsp;|&nbsp; **Domain:** HR and Education
**Tools:** Python (pandas), Oracle SQL / SQLite, Power BI, Excel, Streamlit
**Data note:** Synthetic dataset (fixed seed 42, cut-off 2025-12-31). Real employee-level salary data is confidential and is not published, so no real person is represented. Every number in this project comes from the generated data and can be reproduced by running the scripts.


| Topic | SQLite (executed here) | Oracle (provided scripts) |
| --- | --- | --- |
| Text type | TEXT | VARCHAR2(n) |
| Number type | INTEGER / REAL | NUMBER(p,s) |
| Date type | ISO text YYYY-MM-DD | DATE |
| Drop if exists | DROP TABLE IF EXISTS | PL/SQL block over user_tables (pre-23ai) |
| Year extraction | CAST(substr(hire_date,1,4) AS INTEGER) | EXTRACT(YEAR FROM hire_date) |
| Month text | substr(hire_date,1,7) | TO_CHAR(hire_date,'YYYY-MM') |
| Loading CSV | Python sqlite3 / pandas to_sql | SQL*Loader control file or SQL Developer import |
| Window functions | RANK, DENSE_RANK, LAG supported | Same syntax supported |

The query logic is identical; only the type names and date functions change. Each affected line in `sql/queries.sql` is marked with an [ORACLE] comment.
