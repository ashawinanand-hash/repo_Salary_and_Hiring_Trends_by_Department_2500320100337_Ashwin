-- schema_oracle.sql  (Prompt P7: same star schema for Oracle)
-- Differences from SQLite are marked with [ORACLE].
-- Load data/clean/*.csv with SQL*Loader (see sql/load_oracle.ctl)
-- or Oracle SQL Developer: right-click table -> Import Data.

-- [ORACLE] No DROP TABLE IF EXISTS before 23ai; use this block instead.
BEGIN
  FOR t IN (SELECT table_name FROM user_tables
            WHERE table_name IN ('FACT_EMPLOYEE','DIM_DEPARTMENT','DIM_DATE')) LOOP
    EXECUTE IMMEDIATE 'DROP TABLE ' || t.table_name || ' CASCADE CONSTRAINTS';
  END LOOP;
END;
/

CREATE TABLE dim_department (
    department_id   NUMBER(3)    PRIMARY KEY,               -- [ORACLE] NUMBER not INTEGER
    department      VARCHAR2(50) NOT NULL UNIQUE            -- [ORACLE] VARCHAR2 not TEXT
);

CREATE TABLE dim_date (
    date_key        NUMBER(8)    PRIMARY KEY,
    full_date       DATE         NOT NULL UNIQUE,           -- [ORACLE] real DATE type
    year            NUMBER(4)    NOT NULL CHECK (year BETWEEN 2019 AND 2025),
    quarter         NUMBER(1)    NOT NULL CHECK (quarter BETWEEN 1 AND 4),
    month           NUMBER(2)    NOT NULL CHECK (month BETWEEN 1 AND 12),
    month_name      VARCHAR2(15) NOT NULL,
    year_month      VARCHAR2(7)  NOT NULL,
    day             NUMBER(2)    NOT NULL,
    day_name        VARCHAR2(15) NOT NULL
);

CREATE TABLE fact_employee (
    employee_id               VARCHAR2(10) PRIMARY KEY,
    department_id             NUMBER(3) NOT NULL
                              REFERENCES dim_department(department_id),
    hire_date_key             NUMBER(8) NOT NULL
                              REFERENCES dim_date(date_key),
    gender                    VARCHAR2(10) NOT NULL CHECK (gender IN ('Male','Female')),
    education                 VARCHAR2(30),
    job_role                  VARCHAR2(60) NOT NULL,
    job_level                 VARCHAR2(15) NOT NULL CHECK (job_level IN
                              ('Entry','Associate','Senior','Lead','Manager','Director')),
    location                  VARCHAR2(30) NOT NULL,
    employment_type           VARCHAR2(15) NOT NULL,
    hire_date                 DATE NOT NULL,
    years_experience_at_hire  NUMBER(2) CHECK (years_experience_at_hire >= 0),
    starting_salary_inr       NUMBER(10) NOT NULL CHECK (starting_salary_inr > 0),
    current_salary_inr        NUMBER(10) NOT NULL CHECK (current_salary_inr > 0
                              AND current_salary_inr <= 15000000),
    bonus_inr                 NUMBER(10) DEFAULT 0 NOT NULL CHECK (bonus_inr >= 0),
    total_compensation_inr    NUMBER(10) NOT NULL,
    performance_rating        NUMBER(1) CHECK (performance_rating BETWEEN 1 AND 5),
    employment_status         VARCHAR2(10) NOT NULL
                              CHECK (employment_status IN ('Active','Exited')),
    exit_date                 DATE,
    tenure_years              NUMBER(5,2) CHECK (tenure_years >= 0),
    salary_band               VARCHAR2(15) NOT NULL,
    CHECK (exit_date IS NULL OR exit_date >= hire_date)
);

CREATE INDEX idx_fact_department ON fact_employee(department_id);
CREATE INDEX idx_fact_hire_date  ON fact_employee(hire_date_key);
CREATE INDEX idx_fact_level      ON fact_employee(job_level);
