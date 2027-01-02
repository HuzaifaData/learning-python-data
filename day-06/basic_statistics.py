# Day 6 practice
# Week 1 of my ML plan. Today I looked at basic statistics
# of the clinic data, because ML models need this first.

from pathlib import Path

import pandas as pd

data_file = Path(__file__).parent.parent / "day-02" / "clinic_visits.csv"
visits_data = pd.read_csv(data_file)

# Same cleaning as before
visits_data = visits_data.drop_duplicates()
median_age = visits_data["age"].median()
visits_data["age"] = visits_data["age"].fillna(median_age)

# Mean, median and standard deviation of age and waiting time
print("Age statistics:")
print("Mean age:", round(visits_data["age"].mean(), 1))
print("Median age:", visits_data["age"].median())
print("Standard deviation of age:", round(visits_data["age"].std(), 1))

print("\nWaiting time statistics:")
print("Mean waiting minutes:", round(visits_data["waiting_minutes"].mean(), 1))
print("Median waiting minutes:", visits_data["waiting_minutes"].median())
print("Standard deviation of waiting:", round(visits_data["waiting_minutes"].std(), 1))

# Does age go with waiting time? Correlation tells us this.
# Close to 1 means both go up together, close to 0 means no link.
age_waiting_correlation = visits_data["age"].corr(visits_data["waiting_minutes"])
print("\nCorrelation between age and waiting time:", round(age_waiting_correlation, 2))
print("Older patients waited a bit longer in this small data.")
