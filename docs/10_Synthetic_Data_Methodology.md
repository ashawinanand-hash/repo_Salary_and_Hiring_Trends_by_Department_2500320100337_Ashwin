# Synthetic Data Methodology

**Student:** Ashwin &nbsp;|&nbsp; **Roll No.:** 2500320100337 &nbsp;|&nbsp; **Course:** B.Tech 2nd Year, Data Analytics (ABES)
**Project 11:** Salary and Hiring Trends by Department &nbsp;|&nbsp; **Domain:** HR and Education
**Tools:** Python (pandas), Oracle SQL / SQLite, Power BI, Excel, Streamlit
**Data note:** Synthetic dataset (fixed seed 42, cut-off 2025-12-31). Real employee-level salary data is confidential and is not published, so no real person is represented. Every number in this project comes from the generated data and can be reproduced by running the scripts.


This note records exactly how the synthetic data was made so an evaluator can judge the results. Generator: `src/01_generate_data.py`, seed 42, 1,200 employees.

- Department hiring weights make Engineering the largest department; job-level shares make Entry and Associate about 60% of employees.
- Starting salary = job-level median x department multiplier x location multiplier x 5.5% yearly cohort inflation x experience premium x lognormal noise, rounded to the nearest ₹5,000 (creating real salary ties).
- Current salary grows at about 7% per year of service. Bonus is 0-15% of salary. Exit probability rises with tenure.
- Hiring years follow a rise-peak-dip-recovery pattern (2022 peak, 2023 dip) with January and July seasonal peaks.
- Documented quality problems are then injected (see P4/P6 documents) so cleaning, quarantine and tests have real work to do.

Because department multipliers are built into the generator, the department ranking in the results demonstrates the analysis method; it is not evidence about real market pay.
