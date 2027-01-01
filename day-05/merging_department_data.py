# Day 5 practice
# Today I merged the clinic visits with a small department table.
# Merging means joining two tables using a common column.

from pathlib import Path

import pandas as pd

visits_file = Path(__file__).parent.parent / "day-02" / "clinic_visits.csv"
department_file = Path(__file__).parent / "department_info.csv"

visits_data = pd.read_csv(visits_file)
department_data = pd.read_csv(department_file)

# Same cleaning as before
visits_data = visits_data.drop_duplicates()
median_age = visits_data["age"].median()
visits_data["age"] = visits_data["age"].fillna(median_age)

# Join on the department column, which is in both tables
merged_data = pd.merge(visits_data, department_data, on="department", how="left")

print("Merged data:")
print(merged_data)

# Check that every visit got a doctors_on_duty value
print("\nMissing values after merging:")
print(merged_data.isna().sum())

# Average waiting time and doctors on duty for each department
department_summary = merged_data.groupby("department").agg(
    total_visits=("patient_id", "count"),
    average_waiting_minutes=("waiting_minutes", "mean"),
    doctors_on_duty=("doctors_on_duty", "first"),
)

print("\nSummary by department:")
print(department_summary.round(1))
