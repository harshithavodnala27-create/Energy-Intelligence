
import sqlite3
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

PROJECT_FOLDER = Path(__file__).resolve().parent.parent
DATABASE_PATH = PROJECT_FOLDER / "data" / "energy_analysis.db"
IMAGES_FOLDER = PROJECT_FOLDER / "images"

IMAGES_FOLDER.mkdir(exist_ok=True)

connection = sqlite3.connect(DATABASE_PATH)

query = """
SELECT
    SUBSTR(Date, 1, 4) AS Year,
    COUNT(*) AS Total_Days,
    ROUND(AVG(Estimated_Daily_kWh), 2)
        AS Average_Daily_Consumption_kWh
FROM reliable_daily_consumption
GROUP BY SUBSTR(Date, 1, 4)
ORDER BY Year;
"""

results = pd.read_sql_query(query, connection)
connection.close()

print("YEARLY ENERGY CONSUMPTION ANALYSIS")
print(results.to_string(index=False))

# Create a chart
plt.figure(figsize=(9, 5))
plt.bar(
    results["Year"],
    results["Average_Daily_Consumption_kWh"]
)

plt.title("Average Daily Electricity Consumption by Year")
plt.xlabel("Year")
plt.ylabel("Average Daily Consumption (kWh)")
plt.tight_layout()

# Save the chart
chart_path = IMAGES_FOLDER / "yearly_consumption_analysis.png"
plt.savefig(chart_path, dpi=300)
plt.show()

print("\nChart saved to:", chart_path)
