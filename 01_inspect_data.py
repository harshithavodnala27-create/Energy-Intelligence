



from pathlib import Path
import pandas as pd

# 1. Locate project folders
project_folder = Path(__file__).resolve().parent.parent

data_file = (
    project_folder
    / "data"
    / "raw"
    / "household_power_consumption.txt"
)

output_folder = project_folder / "data" / "processed"
output_file = output_folder / "energy_consumption_cleaned.csv"

# 2. Check the original dataset
if not data_file.exists():
    print("Dataset not found:", data_file)
    raise SystemExit

print("Loading original dataset...")

df = pd.read_csv(
    data_file,
    sep=";",
    na_values=["?"]
)

measurement_columns = [
    "Global_active_power",
    "Global_reactive_power",
    "Voltage",
    "Global_intensity",
    "Sub_metering_1",
    "Sub_metering_2",
    "Sub_metering_3"
]

original_rows = len(df)

# 3. Create a proper timestamp
df["Timestamp"] = pd.to_datetime(
    df["Date"] + " " + df["Time"],
    format="%d/%m/%Y %H:%M:%S",
    errors="coerce"
)

# 4. Remove rows with invalid timestamps
invalid_timestamps = df["Timestamp"].isna().sum()
df = df.dropna(subset=["Timestamp"]).copy()

# 5. Remove rows where all measurements are missing
all_missing = df[measurement_columns].isna().all(axis=1)
removed_missing_rows = int(all_missing.sum())

df = df.loc[~all_missing].copy()

# 6. Sort by time
df = df.sort_values("Timestamp").reset_index(drop=True)

# 7. Save the cleaned dataset
output_folder.mkdir(parents=True, exist_ok=True)

df.to_csv(output_file, index=False)

# 8. Report the results
print("\n--- CLEANING REPORT ---")
print("Original rows:", original_rows)
print("Rows removed (all measurements missing):",
      removed_missing_rows)
print("Invalid timestamps:", invalid_timestamps)
print("Rows retained:", len(df))
print("Remaining missing measurements:")
print(df[measurement_columns].isna().sum())
print("\nEarliest timestamp:", df["Timestamp"].min())
print("Latest timestamp:", df["Timestamp"].max())
print("\nCleaned file saved to:")
print(output_file)
print("\nData cleaning completed successfully!")
print("\n--- COLUMN NAMES ---")
print(df.columns.tolist())