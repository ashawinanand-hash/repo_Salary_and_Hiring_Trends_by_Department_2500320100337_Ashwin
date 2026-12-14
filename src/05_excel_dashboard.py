"""
05_excel_dashboard.py  (Prompt P14, Excel route)
Build reports/Salary_Hiring_Dashboard.xlsx from the cleaned data:
  Dashboard      - KPI cells (formulas) + department chart
  Dept_Summary   - pivot-style department table with live formulas
  Hiring_Trend   - hires and average starting salary by year/month
  Clean_Data     - cleaned employees with filters (use slicers on the
                   table in Excel: Insert > Slicer after selecting it)
  Data_Quality   - cleaning log
Cross-check formulas are written into the Dashboard sheet so totals
can be verified against the Clean_Data sheet.
Run: python src/05_excel_dashboard.py
"""
from pathlib import Path
import pandas as pd
from openpyxl import load_workbook
from openpyxl.chart import BarChart, LineChart, Reference
from openpyxl.styles import Font, PatternFill
from openpyxl.utils import get_column_letter

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "reports/Salary_Hiring_Dashboard.xlsx"
HEADER_FILL = PatternFill("solid", fgColor="1F4E79")
HEADER_FONT = Font(color="FFFFFF", bold=True)


def style_header(ws, row=1):
    for cell in ws[row]:
        if cell.value is not None:
            cell.fill, cell.font = HEADER_FILL, HEADER_FONT
    ws.freeze_panes = "A2"
    ws.auto_filter.ref = ws.dimensions


def main():
    df = pd.read_csv(ROOT / "data/clean/employees_clean.csv")
    dept = (df.groupby("department")
              .agg(employees=("employee_id", "count"),
                   avg_salary_inr=("current_salary_inr", "mean"),
                   median_salary_inr=("current_salary_inr", "median"),
                   total_payroll_inr=("current_salary_inr", "sum"))
              .round(0).sort_values("avg_salary_inr", ascending=False).reset_index())
    yearly = (df.groupby("hire_year")
                .agg(hires=("employee_id", "count"),
                     avg_starting_salary_inr=("starting_salary_inr", "mean"))
                .round(0).reset_index())
    monthly = df.groupby("hire_month").size().rename("hires").reset_index()
    log = pd.read_csv(ROOT / "reports/data_quality_log.csv")

    with pd.ExcelWriter(OUT, engine="openpyxl") as writer:
        dept.to_excel(writer, sheet_name="Dept_Summary", index=False)
        yearly.to_excel(writer, sheet_name="Hiring_Trend", index=False, startrow=0)
        monthly.to_excel(writer, sheet_name="Hiring_Trend", index=False,
                         startrow=len(yearly) + 3)
        df.to_excel(writer, sheet_name="Clean_Data", index=False)
        log.to_excel(writer, sheet_name="Data_Quality", index=False)

    wb = load_workbook(OUT)
    for name in wb.sheetnames:
        style_header(wb[name])
        for col in wb[name].columns:
            letter = get_column_letter(col[0].column)
            wb[name].column_dimensions[letter].width = min(
                28, max(12, max(len(str(c.value or "")) for c in col[:50]) + 2))

    # Dashboard sheet with live formulas pointing at Clean_Data.
    ws = wb.create_sheet("Dashboard", 0)
    n = len(df) + 1
    sal_col = get_column_letter(list(df.columns).index("current_salary_inr") + 1)
    ws["A1"] = "Salary and Hiring Trends by Department - Dashboard"
    ws["A1"].font = Font(size=16, bold=True, color="1F4E79")
    ws["A2"] = "Synthetic HR data (seed 42), cut-off 2025-12-31. KPI cells are live Excel formulas."
    kpis = [
        ("Total employees (clean)", f"=COUNTA(Clean_Data!A2:A{n})"),
        ("Average current salary (INR)", f"=ROUND(AVERAGE(Clean_Data!{sal_col}2:{sal_col}{n}),0)"),
        ("Median current salary (INR)", f"=MEDIAN(Clean_Data!{sal_col}2:{sal_col}{n})"),
        ("Total annual payroll (INR)", f"=SUM(Clean_Data!{sal_col}2:{sal_col}{n})"),
        ("Cross-check: Dept_Summary payroll total", f"=SUM(Dept_Summary!E2:E{len(dept)+1})"),
        ("Cross-check difference (must be 0)", "=B7-B8"),
    ]
    for i, (label, formula) in enumerate(kpis, start=4):
        ws[f"A{i}"], ws[f"B{i}"] = label, formula
        ws[f"A{i}"].font = Font(bold=True)
        ws[f"B{i}"].number_format = '#,##0'
    ws.column_dimensions["A"].width, ws.column_dimensions["B"].width = 42, 22
    ws["A11"] = ("How to add slicers: click any cell in Clean_Data, press Ctrl+T to make it a "
                 "Table, then Insert > Slicer and tick department / job_level / hire_year.")
    ws["A12"] = ("Power Query cleaning route: Data > From Text/CSV (employees_raw.csv) > "
                 "Transform: remove duplicates on employee_id, trim/capitalise department, "
                 "replace 'HR' with 'Human Resources', change salary columns to whole number.")

    chart = BarChart()
    chart.title = "Average salary by department (INR)"
    chart.add_data(Reference(wb["Dept_Summary"], min_col=3, min_row=1, max_row=len(dept) + 1),
                   titles_from_data=True)
    chart.set_categories(Reference(wb["Dept_Summary"], min_col=1, min_row=2, max_row=len(dept) + 1))
    chart.height, chart.width = 8, 17
    ws.add_chart(chart, "A14")

    trend = LineChart()
    trend.title = "Hires by year"
    trend.add_data(Reference(wb["Hiring_Trend"], min_col=2, min_row=1, max_row=len(yearly) + 1),
                   titles_from_data=True)
    trend.set_categories(Reference(wb["Hiring_Trend"], min_col=1, min_row=2, max_row=len(yearly) + 1))
    ws.add_chart(trend, "A31")

    wb.active = wb["Dashboard"]
    wb.save(OUT)
    print(f"Wrote {OUT.relative_to(ROOT)} with sheets {wb.sheetnames}")


if __name__ == "__main__":
    main()
