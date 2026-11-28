
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

# 1. Locate the project folder
project_folder = Path(__file__).resolve().parent.parent

# 2. Locate the cleaned dataset
input_file = (
    project_folder
    / "data"
    / "processed"
    / "energy_consumption_cleaned.csv"
)

# 3. Create folders for analysis results and charts
reports_folder = project_folder / "reports"
images_folder = project_folder / "images"

reports_folder.mkdir(parents=True, exist_ok=True)
images_folder.mkdir(parents=True, exist_ok=True)

# 4. Load the cleaned dataset
print("Loading cleaned electricity data...")

df = pd.read_csv(input_file, parse_dates=["Timestamp"])

print("\nDataset loaded successfully!")
print("Number of rows:", len(df))
print("Number of columns:", len(df.columns))

# 5. Convert electricity readings into useful daily summaries
df["Date"] = df["Timestamp"].dt.date

daily_consumption = (
    df.groupby("Date")["Global_active_power"]
    .mean()
    .reset_index()
)

# The readings are taken every minute.
# Global_active_power is measured in kilowatts.
# Mean kW multiplied by 24 hours estimates daily kWh.
daily_consumption["Estimated_Daily_kWh"] = (
    daily_consumption["Global_active_power"] * 24
)

# 6. Display basic statistics
print("\n--- DAILY CONSUMPTION SUMMARY ---")
print("Number of days:", len(daily_consumption))

print(
    "Average estimated daily consumption (kWh):",
    round(daily_consumption["Estimated_Daily_kWh"].mean(), 2)
)

print(
    "Highest estimated daily consumption (kWh):",
    round(daily_consumption["Estimated_Daily_kWh"].max(), 2)
)

print(
    "Lowest estimated daily consumption (kWh):",
    round(daily_consumption["Estimated_Daily_kWh"].min(), 2)
)

# 7. Find the highest-consumption day
highest_day = daily_consumption.loc[
    daily_consumption["Estimated_Daily_kWh"].idxmax()
]

print("\n--- HIGHEST CONSUMPTION DAY ---")
print("Date:", highest_day["Date"])
print(
    "Estimated consumption (kWh):",
    round(highest_day["Estimated_Daily_kWh"], 2)
)

# 8. Save daily results as a CSV file
daily_output = reports_folder / "daily_consumption_summary.csv"
daily_consumption.to_csv(daily_output, index=False)

print("\nDaily summary saved to:", daily_output)

# 9. Create a daily consumption chart
plt.figure(figsize=(12, 5))

plt.plot(
    daily_consumption["Date"],
    daily_consumption["Estimated_Daily_kWh"]
)

plt.title("Estimated Daily Household Electricity Consumption")
plt.xlabel("Date")
plt.ylabel("Estimated Consumption (kWh)")
plt.xticks(rotation=45)
plt.tight_layout()

chart_output = images_folder / "daily_consumption_trend.png"
plt.savefig(chart_output, dpi=150)
plt.close()

print("Daily trend chart saved to:", chart_output)
print("\nEnergy analysis completed successfully!")

# 10. Analyze monthly electricity consumption

# Create a month column from the timestamp
df["Month"] = df["Timestamp"].dt.to_period("M").astype(str)

# Calculate average power for each month
monthly_consumption = (
    df.groupby("Month")["Global_active_power"]
    .mean()
    .reset_index()
)

# Estimate daily-equivalent consumption in kWh
monthly_consumption["Estimated_Daily_Average_kWh"] = (
    monthly_consumption["Global_active_power"] * 24
)

# Display the 10 months with the highest average daily-equivalent use
top_months = monthly_consumption.sort_values(
    "Estimated_Daily_Average_kWh",
    ascending=False
).head(10)

print("\n--- TOP 10 MONTHS BY AVERAGE POWER ---")
print(
    top_months[
        ["Month", "Estimated_Daily_Average_kWh"]
    ].to_string(index=False)
)

# Save the monthly analysis
monthly_output = reports_folder / "monthly_consumption_summary.csv"
monthly_consumption.to_csv(monthly_output, index=False)

# Create a monthly trend chart
plt.figure(figsize=(14, 6))

plt.plot(
    monthly_consumption["Month"],
    monthly_consumption["Estimated_Daily_Average_kWh"],
    marker="o"
)

plt.title("Monthly Trend in Average Daily-Equivalent Electricity Use")
plt.xlabel("Month")
plt.ylabel("Estimated Daily-Equivalent Consumption (kWh)")
plt.xticks(rotation=90)
plt.tight_layout()

monthly_chart = images_folder / "monthly_consumption_trend.png"
plt.savefig(monthly_chart, dpi=150)
plt.close()

print("\nMonthly summary saved to:", monthly_output)
print("Monthly chart saved to:", monthly_chart)
print("\nMonthly analysis completed successfully!")

# 11. Validate the number of readings per day

daily_reading_counts = (
    df.groupby("Date")
    .size()
    .reset_index(name="Reading_Count")
)

# A complete day should have 1,440 minute-level readings
daily_reading_counts["Is_Complete_Day"] = (
    daily_reading_counts["Reading_Count"] == 1440
)

print("\n--- DAILY DATA QUALITY CHECK ---")
print("Total dates:", len(daily_reading_counts))

print(
    "Dates with 1,440 readings:",
    int(daily_reading_counts["Is_Complete_Day"].sum())
)

print(
    "Dates with fewer or more than 1,440 readings:",
    int((~daily_reading_counts["Is_Complete_Day"]).sum())
)

print("\nDates with the fewest readings:")
print(
    daily_reading_counts
    .sort_values("Reading_Count")
    .head(10)
    .to_string(index=False)
)

# Save the data quality report
quality_output = reports_folder / "daily_data_quality.csv"
daily_reading_counts.to_csv(quality_output, index=False)

print("\nDaily data quality report saved to:", quality_output)
print("\nDaily validation completed successfully!")

# 12. Create a reliable daily consumption report

# Count readings for each date
daily_reading_counts = (
    df.groupby("Date")
    .size()
    .reset_index(name="Reading_Count")
)

# Identify complete days
complete_dates = daily_reading_counts.loc[
    daily_reading_counts["Reading_Count"] == 1440,
    "Date"
]

# Keep only records from complete days
complete_day_data = df[df["Date"].isin(complete_dates)].copy()

# Calculate daily average power
reliable_daily = (
    complete_day_data
    .groupby("Date")["Global_active_power"]
    .mean()
    .reset_index()
)

# Convert average power to estimated daily energy
reliable_daily["Estimated_Daily_kWh"] = (
    reliable_daily["Global_active_power"] * 24
)

# Save the report
reliable_output = (
    reports_folder / "reliable_daily_consumption.csv"
)

reliable_daily.to_csv(reliable_output, index=False)

# Display results
print("\n--- COMPLETE-DAY CONSUMPTION ANALYSIS ---")
print("Complete days analyzed:", len(reliable_daily))

print(
    "Average estimated daily consumption (kWh):",
    round(reliable_daily["Estimated_Daily_kWh"].mean(), 2)
)

highest = reliable_daily.loc[
    reliable_daily["Estimated_Daily_kWh"].idxmax()
]

print("Highest-consumption date:", highest["Date"])
print(
    "Highest estimated consumption (kWh):",
    round(highest["Estimated_Daily_kWh"], 2)
)

print("\nReliable daily report saved to:", reliable_output)
print("\nComplete-day analysis finished!")

# DAY-OF-WEEK ENERGY CONSUMPTION ANALYSIS

# Convert Date column into datetime format
reliable_daily["Date"] = pd.to_datetime(reliable_daily["Date"])

# Extract day of the week
reliable_daily["Day_of_Week"] = reliable_daily["Date"].dt.day_name()

# Calculate average consumption for each day
weekday_results = (
    reliable_daily.groupby("Day_of_Week")["Estimated_Daily_kWh"]
    .mean()
    .reindex([
        "Monday", "Tuesday", "Wednesday", "Thursday",
        "Friday", "Saturday", "Sunday"
    ])
    .reset_index()
)

weekday_results["Estimated_Daily_kWh"] = (
    weekday_results["Estimated_Daily_kWh"].round(2)
)

print("\n--- DAY-OF-WEEK CONSUMPTION ANALYSIS ---")
print(weekday_results.to_string(index=False))

# Create chart
plt.figure(figsize=(10, 5))
plt.bar(
    weekday_results["Day_of_Week"],
    weekday_results["Estimated_Daily_kWh"]
)

plt.title("Average Electricity Consumption by Day of Week")
plt.xlabel("Day of Week")
plt.ylabel("Average Consumption (kWh)")
plt.xticks(rotation=30)
plt.tight_layout()

# Save chart

# Save chart in the existing images folder
chart_path = Path("../images/weekday_consumption_analysis.png")
chart_path.parent.mkdir(parents=True, exist_ok=True)

plt.savefig(chart_path, dpi=300)

plt.show()

print("\nWeekday chart saved to:", chart_path)


# HOURLY ENERGY CONSUMPTION ANALYSIS

# Find the project folder reliably
PROJECT_ROOT = Path(__file__).resolve().parents[1]

# Load the cleaned dataset
data_path = (
    PROJECT_ROOT
    / "data"
    / "processed"
    / "energy_consumption_cleaned.csv"
)

hourly_df = pd.read_csv(data_path)

# Convert timestamp to datetime
hourly_df["Timestamp"] = pd.to_datetime(hourly_df["Timestamp"])

# Extract hour from timestamp
hourly_df["Hour"] = hourly_df["Timestamp"].dt.hour

# Calculate average active power for each hour
hourly_results = (
    hourly_df.groupby("Hour")["Global_active_power"]
    .mean()
    .round(3)
    .reset_index()
)

print("\n--- HOURLY ENERGY CONSUMPTION ANALYSIS ---")
print(hourly_results.to_string(index=False))

# Create chart
plt.figure(figsize=(10, 5))
plt.bar(
    hourly_results["Hour"],
    hourly_results["Global_active_power"]
)

plt.title("Average Electricity Consumption by Hour")
plt.xlabel("Hour of Day (0–23)")
plt.ylabel("Average Active Power (kW)")
plt.xticks(range(24))
plt.tight_layout()

# Save chart inside the project's images folder
chart_path = PROJECT_ROOT / "images" / "hourly_consumption_analysis.png"
chart_path.parent.mkdir(parents=True, exist_ok=True)

plt.savefig(chart_path, dpi=300)
plt.show()

print("\nHourly chart saved to:", chart_path)
