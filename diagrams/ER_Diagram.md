# ER Diagram - Salary and Hiring Trends by Department

Render this Mermaid diagram on GitHub, or redraw it in draw.io using
the entities, attributes and relationships below.

```mermaid
erDiagram
    DIM_DEPARTMENT ||--o{ FACT_EMPLOYEE : "employs"
    DIM_DATE ||--o{ FACT_EMPLOYEE : "hire date"
    DIM_DEPARTMENT {
        int department_id PK
        string department
    }
    DIM_DATE {
        int date_key PK
        date full_date
        int year
        int quarter
        int month
        string month_name
        string year_month
        int day
        string day_name
    }
    FACT_EMPLOYEE {
        string employee_id PK
        int department_id FK
        int hire_date_key FK
        string gender
        string education
        string job_role
        string job_level
        string location
        string employment_type
        date hire_date
        int years_experience_at_hire
        int starting_salary_inr
        int current_salary_inr
        int bonus_inr
        int total_compensation_inr
        int performance_rating
        string employment_status
        date exit_date
        float tenure_years
        string salary_band
    }
```

Relationships: one department has many employees; one calendar date
has many hires. Every employee belongs to exactly one department and
has exactly one hire date.
