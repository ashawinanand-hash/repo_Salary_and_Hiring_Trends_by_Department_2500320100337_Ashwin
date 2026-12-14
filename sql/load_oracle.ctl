-- load_oracle.ctl - SQL*Loader control file for fact_employee (Oracle route)
-- Usage:  sqlldr userid=<user>/<password> control=sql/load_oracle.ctl
-- Load dim_department and dim_date first (same pattern), then this file.
-- Empty exit_date in the CSV loads as NULL.
LOAD DATA
INFILE 'data/clean/fact_employee.csv'
INTO TABLE fact_employee
FIELDS TERMINATED BY ',' OPTIONALLY ENCLOSED BY '"'
TRAILING NULLCOLS
(
  employee_id,
  department_id,
  hire_date_key,
  gender,
  education,
  job_role,
  job_level,
  location,
  employment_type,
  hire_date     DATE 'YYYY-MM-DD',
  years_experience_at_hire,
  starting_salary_inr,
  current_salary_inr,
  bonus_inr,
  total_compensation_inr,
  performance_rating,
  employment_status,
  exit_date     DATE 'YYYY-MM-DD',
  tenure_years,
  salary_band
)
