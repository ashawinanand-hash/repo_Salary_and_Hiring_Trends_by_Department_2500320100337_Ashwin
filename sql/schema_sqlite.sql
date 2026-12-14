-- schema_sqlite.sql  (Prompt P7: star schema, SQLite version)
-- Grain of fact_employee: one row per employee.
PRAGMA foreign_keys = ON;

DROP TABLE IF EXISTS fact_employee;
DROP TABLE IF EXISTS dim_department;
DROP TABLE IF EXISTS dim_date;

CREATE TABLE dim_department (
    department_id   INTEGER PRIMARY KEY,
    department      TEXT NOT NULL UNIQUE
);

CREATE TABLE dim_date (
    date_key        INTEGER PRIMARY KEY,          -- YYYYMMDD
    full_date       TEXT NOT NULL UNIQUE,         -- ISO date YYYY-MM-DD
    year            INTEGER NOT NULL CHECK (year BETWEEN 2019 AND 2025),
    quarter         INTEGER NOT NULL CHECK (quarter BETWEEN 1 AND 4),
    month           INTEGER NOT NULL CHECK (month BETWEEN 1 AND 12),
    month_name      TEXT NOT NULL,
    year_month      TEXT NOT NULL,                -- YYYY-MM
    day             INTEGER NOT NULL,
    day_name        TEXT NOT NULL
);

CREATE TABLE fact_employee (
    employee_id               TEXT PRIMARY KEY,
    department_id             INTEGER NOT NULL REFERENCES dim_department(department_id),
    hire_date_key             INTEGER NOT NULL REFERENCES dim_date(date_key),
    gender                    TEXT NOT NULL CHECK (gender IN ('Male','Female')),
    education                 TEXT,
    job_role                  TEXT NOT NULL,
    job_level                 TEXT NOT NULL CHECK (job_level IN
                              ('Entry','Associate','Senior','Lead','Manager','Director')),
    location                  TEXT NOT NULL,
    employment_type           TEXT NOT NULL,
    hire_date                 TEXT NOT NULL,
    years_experience_at_hire  INTEGER CHECK (years_experience_at_hire >= 0),
    starting_salary_inr       INTEGER NOT NULL CHECK (starting_salary_inr > 0),
    current_salary_inr        INTEGER NOT NULL CHECK (current_salary_inr > 0
                              AND current_salary_inr <= 15000000),
    bonus_inr                 INTEGER NOT NULL DEFAULT 0 CHECK (bonus_inr >= 0),
    total_compensation_inr    INTEGER NOT NULL,
    performance_rating        INTEGER CHECK (performance_rating BETWEEN 1 AND 5),
    employment_status         TEXT NOT NULL CHECK (employment_status IN ('Active','Exited')),
    exit_date                 TEXT,
    tenure_years              REAL CHECK (tenure_years >= 0),
    salary_band               TEXT NOT NULL,
    CHECK (exit_date IS NULL OR exit_date >= hire_date)
);

CREATE INDEX idx_fact_department ON fact_employee(department_id);
CREATE INDEX idx_fact_hire_date  ON fact_employee(hire_date_key);
CREATE INDEX idx_fact_level      ON fact_employee(job_level);
