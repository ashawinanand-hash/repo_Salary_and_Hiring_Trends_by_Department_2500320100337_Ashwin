-- views.sql - reusable views (SQLite and Oracle compatible)

CREATE VIEW vw_department_salary_summary AS
SELECT d.department,
       COUNT(*)                             AS employees,
       ROUND(AVG(f.current_salary_inr))     AS avg_salary_inr,
       MIN(f.current_salary_inr)            AS min_salary_inr,
       MAX(f.current_salary_inr)            AS max_salary_inr,
       SUM(f.current_salary_inr)            AS total_payroll_inr
FROM fact_employee f
JOIN dim_department d ON d.department_id = f.department_id
GROUP BY d.department;

CREATE VIEW vw_monthly_hiring AS
SELECT substr(hire_date, 1, 7) AS hire_month,  -- Oracle: TO_CHAR(hire_date,'YYYY-MM')
       COUNT(*)                AS hires,
       ROUND(AVG(starting_salary_inr)) AS avg_starting_salary_inr
FROM fact_employee
GROUP BY substr(hire_date, 1, 7);

CREATE VIEW vw_active_employees AS
SELECT f.*, d.department
FROM fact_employee f
JOIN dim_department d ON d.department_id = f.department_id
WHERE f.employment_status = 'Active';
