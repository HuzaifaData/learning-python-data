# Day 3 practice
# Today I used the same clinic visits file from day 2.
# I cleaned it again and made a bar chart of waiting time.

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

data_file = Path(__file__).parent.parent / "day-02" / "clinic_visits.csv"
visits_data = pd.read_csv(data_file)

# Same cleaning as day 2
visits_data = visits_data.drop_duplicates()
median_age = visits_data["age"].median()
visits_data["age"] = visits_data["age"].fillna(median_age)

# Patients who waited more than 20 minutes
long_wait_patients = visits_data[visits_data["waiting_minutes"] > 20]
print("Patients who waited more than 20 minutes:")
print(long_wait_patients)

# Average waiting time in each department
average_waiting = visits_data.groupby("department")["waiting_minutes"].mean()
print("\nAverage waiting time by department:")
print(average_waiting.round(1))

# Bar chart of the same result
average_waiting.plot(kind="bar", color="steelblue")
plt.title("Average waiting time by department")
plt.xlabel("Department")
plt.ylabel("Minutes")
plt.xticks(rotation=0)
plt.tight_layout()

chart_file = Path(__file__).parent / "waiting_time_chart.png"
plt.savefig(chart_file)
print("\nChart saved as waiting_time_chart.png")
