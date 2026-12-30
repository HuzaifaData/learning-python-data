# Day 4 practice
# This is week 1 of my ML plan, so I am still on pandas basics.
# Today I sorted the clinic data and made age groups.

from pathlib import Path

import pandas as pd

data_file = Path(__file__).parent.parent / "day-02" / "clinic_visits.csv"
visits_data = pd.read_csv(data_file)

# Same cleaning as before
visits_data = visits_data.drop_duplicates()
median_age = visits_data["age"].median()
visits_data["age"] = visits_data["age"].fillna(median_age)

# Sort patients by waiting time, longest first
sorted_visits = visits_data.sort_values("waiting_minutes", ascending=False)
print("Patients sorted by waiting time:")
print(sorted_visits)


# Make a simple age group for each patient
def get_age_group(age):
    if age < 30:
        return "under 30"
    elif age < 45:
        return "30 to 44"
    else:
        return "45 and above"


visits_data["age_group"] = visits_data["age"].apply(get_age_group)

print("\nPatients in each age group:")
print(visits_data["age_group"].value_counts())

print("\nAverage waiting time by age group:")
print(visits_data.groupby("age_group")["waiting_minutes"].mean().round(1))
