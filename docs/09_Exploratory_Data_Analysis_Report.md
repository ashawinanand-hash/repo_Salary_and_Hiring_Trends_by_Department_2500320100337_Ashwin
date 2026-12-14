# P9-P10 - Exploratory Data Analysis Report

**Student:** Ashwin &nbsp;|&nbsp; **Roll No.:** 2500320100337 &nbsp;|&nbsp; **Course:** B.Tech 2nd Year, Data Analytics (ABES)
**Project 11:** Salary and Hiring Trends by Department &nbsp;|&nbsp; **Domain:** HR and Education
**Tools:** Python (pandas), Oracle SQL / SQLite, Power BI, Excel, Streamlit
**Data note:** Synthetic dataset (fixed seed 42, cut-off 2025-12-31). Real employee-level salary data is confidential and is not published, so no real person is represented. Every number in this project comes from the generated data and can be reproduced by running the scripts.


Analysis code: `src/04_analysis_charts.py` (KPIs and charts) and `notebook/09_Exploratory_Data_Analysis.ipynb` (step-by-step notebook). KPI values are saved in `reports/kpis.json`; charts are in `visualizations/`.

## Headline KPIs
| KPI | Value |
| --- | --- |
| Clean employees | 1,143 (903 active, 240 exited) |
| Departments | 9 |
| Average current salary | ₹1,940,483 (19.40 LPA) |
| Median current salary | ₹1,350,000 (13.50 LPA) |
| Total annual payroll | ₹2,217,972,222 |
| Highest average salary department | Data & Analytics - 24.84 LPA |
| Lowest average salary department | Customer Support - 10.84 LPA |
| Largest department | Engineering - 302 employees |
| Peak hiring year / month | 2022 (243 hires) / 2022-03 (27 hires) |
| Female share | 40.5% |
| Attrition rate (all cohorts) | 21.0% |

## Department summary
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

## Hiring by year
| Hire year | Hires | Avg starting salary (INR) |
| --- | --- | --- |
| 2019 | 89 | 1,458,820 |
| 2020 | 93 | 1,386,720 |
| 2021 | 201 | 1,485,572 |
| 2022 | 243 | 1,690,267 |
| 2023 | 152 | 1,464,605 |
| 2024 | 188 | 1,736,223 |
| 2025 | 177 | 1,794,379 |

## Insights
1. **Pay gap between departments is large.** Data & Analytics averages 24.84 LPA, about 2.3 times Customer Support at 10.84 LPA. Any company-wide average therefore hides more than it reveals; department and job level must always be shown together.
2. **Average salary is well above the median** (19.40 LPA vs 13.50 LPA), because a small number of Lead, Manager and Director salaries pull the mean up. The median is the fairer "typical employee" figure.
3. **Hiring peaked in 2022** (243 hires), dipped in 2023 (152) and recovered in 2024-2025. Monthly hiring also shows January/July seasonality in the monthly trend chart.
4. **Starting salaries rose over the period**, from an average of 14.59 LPA for the 2019 cohort to 17.94 LPA for 2025, with a dip for the 2020 and 2023 cohorts when hiring was more junior or slower.
5. **Engineering dominates cost.** It is the largest department (302 employees) and accounts for 31.2% of payroll, so small percentage changes in Engineering pay move the total budget more than large changes in small departments.
6. **Raw gender averages need care.** Female employees average 18.04 LPA and male employees 20.34 LPA overall, but this mixes department and job-level composition. The correct check is within department and level (SQL Q7-Q8) before drawing any conclusion.

## Charts
1. `01_avg_median_salary_by_department.png` - average vs median salary by department.
2. `02_monthly_hiring_trend.png` - monthly hires with 3-month average.
3. `03_hiring_and_starting_salary_by_year.png` - hires and average starting salary by year.
4. `04_salary_by_job_level.png` - salary spread by job level.
5. `05_salary_band_mix_by_department.png` - salary-band mix by department.
6. `06_headcount_vs_payroll_share.png` - headcount share vs payroll share.
