
import sqlite3
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

# Project paths
PROJECT_FOLDER = Path(__file__).resolve().parent.parent
DATABASE_PATH = PROJECT_FOLDER / "data" / "energy_analysis.db"

# Connect to the database
connection = sqlite3.connect(DATABASE_PATH)

# 1. Top 10 highest-consumption days
top_days_query = """
SELECT
    Date,
    ROUND(Estimated_Daily_kWh, 2) AS Consumption_kWh
FROM reliable_daily_consumption
ORDER BY Estimated_Daily_kWh DESC
LIMIT 10;
"""

top_days = pd.read_sql_query(top_days_query, connection)

print("\n--- TOP 10 HIGHEST-CONSUMPTION DAYS ---")
print(top_days.to_string(index=False))

# 2. Overall average daily consumption
average_query = """
SELECT
    COUNT(*) AS Total_Days,
    ROUND(AVG(Estimated_Daily_kWh), 2) AS Average_Consumption_kWh
FROM reliable_daily_consumption;
"""

average_result = pd.read_sql_query(average_query, connection)

print("\n--- OVERALL DAILY CONSUMPTION ---")
print(average_result.to_string(index=False))

# 3. Days above 30 kWh
high_days_query = """
SELECT
    COUNT(*) AS Days_Above_30_kWh
FROM reliable_daily_consumption
WHERE Estimated_Daily_kWh > 30;
"""

high_days = pd.read_sql_query(high_days_query, connection)

print("\n--- DAYS ABOVE 30 kWh ---")
print(high_days.to_string(index=False))

connection.close()


# 4. VISUALIZE THE TOP 10 HIGHEST-CONSUMPTION DAYS

# Sort the results for a clear chart
top_days_chart = top_days.sort_values(
    by="Consumption_kWh",
    ascending=True
)

# Create the bar chart
plt.figure(figsize=(11, 6))

plt.barh(
    top_days_chart["Date"],
    top_days_chart["Consumption_kWh"]
)

plt.title("Top 10 Highest Electricity Consumption Days")
plt.xlabel("Estimated Daily Consumption (kWh)")
plt.ylabel("Date")
plt.tight_layout()

# Save chart in the project's images folder
PROJECT_FOLDER = Path(__file__).resolve().parent.parent
IMAGES_FOLDER = PROJECT_FOLDER / "images"
IMAGES_FOLDER.mkdir(parents=True, exist_ok=True)

chart_path = IMAGES_FOLDER / "top_10_consumption_days.png"

plt.savefig(chart_path, dpi=300, bbox_inches="tight")
plt.show()

print("\nTop 10 consumption chart saved to:", chart_path)
