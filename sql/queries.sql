-- queries.sql (Prompt P8) - 10 business questions.
-- SQLite dialect; Oracle differences are noted per query.
-- Each query starts with a "-- Qn:" marker so that
-- src/03_load_sqlite_and_run_queries.py can split and save results.

-- Q1: Headcount, average / median-proxy / min / max salary by department (JOIN + GROUP BY)
SELECT d.department,
       COUNT(*)                              AS employees,
       ROUND(AVG(f.current_salary_inr))      AS avg_salary_inr,
       MIN(f.current_salary_inr)             AS min_salary_inr,
       MAX(f.current_salary_inr)             AS max_salary_inr,
       ROUND(AVG(f.total_compensation_inr))  AS avg_total_comp_inr
FROM fact_employee f
JOIN dim_department d ON d.department_id = f.department_id
GROUP BY d.department
ORDER BY avg_salary_inr DESC;

-- Q2: Salary rank of every employee inside their department (RANK + DENSE_RANK)
-- RANK skips numbers after a tie (1,2,2,4); DENSE_RANK does not (1,2,2,3).
-- Salaries are rounded to the nearest 5,000 in the source, so ties are real.
SELECT d.department, f.employee_id, f.job_level, f.current_salary_inr,
       RANK()       OVER (PARTITION BY d.department
                          ORDER BY f.current_salary_inr DESC) AS salary_rank,
       DENSE_RANK() OVER (PARTITION BY d.department
                          ORDER BY f.current_salary_inr DESC) AS salary_dense_rank
FROM fact_employee f
JOIN dim_department d ON d.department_id = f.department_id
ORDER BY d.department, salary_rank, f.employee_id;

-- Q3: Top 5 highest-paid employees per department (window function + filter)
-- [ORACLE] same syntax works in Oracle.
SELECT department, employee_id, job_level, current_salary_inr, salary_rank
FROM (
    SELECT d.department, f.employee_id, f.job_level, f.current_salary_inr,
           RANK() OVER (PARTITION BY d.department
                        ORDER BY f.current_salary_inr DESC) AS salary_rank
    FROM fact_employee f
    JOIN dim_department d ON d.department_id = f.department_id
)
WHERE salary_rank <= 5
ORDER BY department, salary_rank;

-- Q4: Hiring trend by month with month-on-month change (LAG window function)
SELECT hire_month, hires,
       hires - LAG(hires) OVER (ORDER BY hire_month) AS change_vs_prev_month,
       SUM(hires) OVER (ORDER BY hire_month)         AS cumulative_hires
FROM (
    SELECT substr(hire_date, 1, 7) AS hire_month, COUNT(*) AS hires
    -- [ORACLE] use TO_CHAR(hire_date, 'YYYY-MM') instead of substr(...)
    FROM fact_employee
    GROUP BY substr(hire_date, 1, 7)
)
ORDER BY hire_month;

-- Q5: Hiring by year and department (trend table for the dashboard)
SELECT CAST(substr(f.hire_date, 1, 4) AS INTEGER) AS hire_year,
       -- [ORACLE] EXTRACT(YEAR FROM f.hire_date)
       d.department, COUNT(*) AS hires,
       ROUND(AVG(f.starting_salary_inr)) AS avg_starting_salary_inr
FROM fact_employee f
JOIN dim_department d ON d.department_id = f.department_id
GROUP BY hire_year, d.department
ORDER BY hire_year, hires DESC;

-- Q6: Salary band distribution by department (CASE expression)
SELECT d.department,
       CASE WHEN f.current_salary_inr <  500000 THEN '<5 LPA'
            WHEN f.current_salary_inr < 1000000 THEN '5-10 LPA'
            WHEN f.current_salary_inr < 1500000 THEN '10-15 LPA'
            WHEN f.current_salary_inr < 2500000 THEN '15-25 LPA'
            ELSE '25+ LPA' END AS salary_band,
       COUNT(*) AS employees
FROM fact_employee f
JOIN dim_department d ON d.department_id = f.department_id
GROUP BY d.department, salary_band
ORDER BY d.department, MIN(f.current_salary_inr);

-- Q7: Average salary by job level and department (pay-structure check)
SELECT d.department, f.job_level, COUNT(*) AS employees,
       ROUND(AVG(f.current_salary_inr)) AS avg_salary_inr
FROM fact_employee f
JOIN dim_department d ON d.department_id = f.department_id
GROUP BY d.department, f.job_level
ORDER BY d.department,
         CASE f.job_level WHEN 'Entry' THEN 1 WHEN 'Associate' THEN 2
              WHEN 'Senior' THEN 3 WHEN 'Lead' THEN 4
              WHEN 'Manager' THEN 5 ELSE 6 END;

-- Q8: Average salary by gender within department (raw gap - read with Q7:
--     level mix inside a department affects this number)
SELECT d.department, f.gender, COUNT(*) AS employees,
       ROUND(AVG(f.current_salary_inr)) AS avg_salary_inr
FROM fact_employee f
JOIN dim_department d ON d.department_id = f.department_id
GROUP BY d.department, f.gender
ORDER BY d.department, f.gender;

-- Q9: Attrition rate and average tenure of exited employees by department
SELECT d.department, COUNT(*) AS employees,
       SUM(CASE WHEN f.employment_status = 'Exited' THEN 1 ELSE 0 END) AS exited,
       ROUND(100.0 * SUM(CASE WHEN f.employment_status = 'Exited' THEN 1 ELSE 0 END)
             / COUNT(*), 1) AS attrition_rate_pct,
       ROUND(AVG(CASE WHEN f.employment_status = 'Exited'
                      THEN f.tenure_years END), 2) AS avg_tenure_exited_years
FROM fact_employee f
JOIN dim_department d ON d.department_id = f.department_id
GROUP BY d.department
ORDER BY attrition_rate_pct DESC;

-- Q10: Payroll cost share by department (what fraction of total salary
--      cost does each department account for?)
SELECT d.department, COUNT(*) AS employees,
       SUM(f.current_salary_inr) AS total_payroll_inr,
       ROUND(100.0 * SUM(f.current_salary_inr)
             / (SELECT SUM(current_salary_inr) FROM fact_employee), 1) AS payroll_share_pct,
       ROUND(100.0 * COUNT(*)
             / (SELECT COUNT(*) FROM fact_employee), 1) AS headcount_share_pct
FROM fact_employee f
JOIN dim_department d ON d.department_id = f.department_id
GROUP BY d.department
ORDER BY payroll_share_pct DESC;
