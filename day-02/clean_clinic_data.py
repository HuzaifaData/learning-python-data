# Day 2 practice with pandas
# I took a small clinic visits file and cleaned it a little.
# The file has one duplicate row and two missing ages.

from pathlib import Path

import pandas as pd

file_path = Path(__file__).parent / "clinic_visits.csv"
df = pd.read_csv(file_path)

print("Rows before cleaning:", len(df))
print("Missing values:")
print(df.isna().sum())

# Remove the duplicate row
df = df.drop_duplicates()

# Fill missing ages with the median age
median_age = df["age"].median()
df["age"] = df["age"].fillna(median_age)

print("\nRows after cleaning:", len(df))
print("Median age used for missing values:", median_age)

# Average waiting time in each department
summary = df.groupby("department")["waiting_minutes"].agg(["count", "mean"])
summary = summary.rename(columns={"count": "visits", "mean": "avg_waiting_minutes"})

print("\nVisits and average waiting time by department:")
print(summary.round(1))
