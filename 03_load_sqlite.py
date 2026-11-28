
import sqlite3
import pandas as pd
from pathlib import Path

# Project folder
PROJECT_DIR = Path(__file__).resolve().parent.parent

# File paths
csv_path = PROJECT_DIR / "reports" / "reliable_daily_consumption.csv"
db_path = PROJECT_DIR / "data" / "energy_analysis.db"

# Create the data folder if needed
db_path.parent.mkdir(parents=True, exist_ok=True)

# Load the reliable daily report
df = pd.read_csv(csv_path)

print("CSV loaded successfully!")
print("Rows:", len(df))
print("Columns:", df.columns.tolist())

# Store the report in SQLite
with sqlite3.connect(db_path) as connection:
    df.to_sql(
        "reliable_daily_consumption",
        connection,
        if_exists="replace",
        index=False
    )

    print("\nDatabase table created successfully!")

    # Verify the imported data
    result = pd.read_sql_query(
        "SELECT * FROM reliable_daily_consumption LIMIT 5",
        connection
    )

    print("\nFirst 5 rows:")
    print(result.to_string(index=False))

print("\nSQLite import completed successfully!")
print("Database:", db_path)
