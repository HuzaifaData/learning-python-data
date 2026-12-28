# Day 2 practice with pandas
# I took a small clinic visits file and cleaned it a little.
# The file has one duplicate row and two missing ages.

from pathlib import Path

import pandas as pd

data_file = Path(__file__).parent / "clinic_visits.csv"
visits_data = pd.read_csv(data_file)

print("Rows before cleaning:", len(visits_data))
print("Missing values:")
print(visits_data.isna().sum())

# Remove the duplicate row
visits_data = visits_data.drop_duplicates()

# Fill missing ages with the median age
median_age = visits_data["age"].median()
visits_data["age"] = visits_data["age"].fillna(median_age)

print("\nRows after cleaning:", len(visits_data))
print("Median age used for missing values:", median_age)

# Average waiting time in each department
department_summary = visits_data.groupby("department")["waiting_minutes"].agg(["count", "mean"])
department_summary = department_summary.rename(
    columns={"count": "visits", "mean": "average_waiting_minutes"}
)

print("\nVisits and average waiting time by department:")
print(department_summary.round(1))
