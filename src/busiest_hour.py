
#Purpose: Analyses charging activity to identify the busiest hour.
#My Work: Worked on hourly data analysis and result interpretation.
#AI Assistance: Helped with analysis logic and code development.


import pandas as pd
from sqlalchemy import create_engine
import os
from dotenv import load_dotenv

if __name__ == "__main__":
    def analyse_busiest_hour():
        ...

    analyse_busiest_hour()

# Load environment variables
load_dotenv()

# Get the Supabase database URL
DATABASE_URL = os.getenv("SUPABASE_DB_URL")

# Create database connection
engine = create_engine(DATABASE_URL)

print("Database connection configured successfully!")

# Test database connection
try:
    with engine.connect() as connection:
        print("Connected to Supabase successfully!")

except Exception as error:
    print("Database connection failed:")
    print(error)

# Retrieve occupancy observations
query = """
SELECT
    station_id,
    collected_at,
    occupied,
    total_chargers,
    occupancy_percentage
FROM public.availability_observations
ORDER BY collected_at;
"""

df = pd.read_sql(query, engine)

print("\n--- OCCUPANCY DATA ---")
print(df.head())

print("\nTotal records:", len(df))   

# Convert UTC timestamps to Dublin local time
df["collected_at"] = pd.to_datetime(df["collected_at"], utc=True)

df["local_time"] = df["collected_at"].dt.tz_convert(
    "Europe/Dublin"
)

# Extract the hour
df["hour"] = df["local_time"].dt.hour

print("\n--- DUBLIN LOCAL TIME ---")
print(df[["collected_at", "local_time", "hour"]].head())

print("\nAvailable hours:")
print(sorted(df["hour"].unique()))

# Calculate overall occupancy for each hour
hourly_occupancy = (
    df.groupby("hour")
    .agg(
        occupied_chargers=("occupied", "sum"),
        total_chargers=("total_chargers", "sum")
    )
    .reset_index()
)

hourly_occupancy["overall_occupancy"] = (
    hourly_occupancy["occupied_chargers"]
    / hourly_occupancy["total_chargers"]
) * 100

print("\n--- OVERALL OCCUPANCY BY HOUR ---")
print(hourly_occupancy.round(2))

# Identify the busiest observed hour
busiest_hour = hourly_occupancy.loc[
    hourly_occupancy["overall_occupancy"].idxmax()
]

print("\n--- BUSIEST OBSERVED HOUR ---")
print("Hour:", int(busiest_hour["hour"]))
print("Overall occupancy:", round(
    busiest_hour["overall_occupancy"], 2
), "%")

# Check the number of observations and days per hour
hourly_coverage = (
    df.groupby("hour")
    .agg(
        observation_count=("hour", "count"),
        days_observed=("local_time", lambda x: x.dt.date.nunique())
    )
    .reset_index()
)

print("\n--- HOURLY DATA COVERAGE ---")
print(hourly_coverage)

# Calculate occupancy separately for each date and hour
df["local_date"] = df["local_time"].dt.date

batch_hourly = (
    df.groupby(["local_date", "hour"])
    .agg(
        occupied_chargers=("occupied", "sum"),
        total_chargers=("total_chargers", "sum"),
        stations_observed=("station_id", "nunique")
    )
    .reset_index()
)

batch_hourly["overall_occupancy"] = (
    batch_hourly["occupied_chargers"]
    / batch_hourly["total_chargers"]
) * 100

# Calculate average occupancy for each hour across dates
hourly_summary = (
    batch_hourly.groupby("hour")
    .agg(
        average_occupancy=("overall_occupancy", "mean"),
        days_observed=("local_date", "nunique"),
        collection_batches=("overall_occupancy", "count")
    )
    .reset_index()
)

print("\n--- DAILY-BATCH HOURLY SUMMARY ---")
print(hourly_summary.round(2))

# Identify the busiest observed hour
busiest_hour = hourly_summary.loc[
    hourly_summary["average_occupancy"].idxmax()
]

print("\n--- FINAL BUSIEST OBSERVED HOUR ---")
print("Hour:", int(busiest_hour["hour"]))
print("Average occupancy:", round(
    busiest_hour["average_occupancy"], 2
), "%")
print("Days observed:", int(busiest_hour["days_observed"]))

# Export hourly average occupancy to CSV
import os

os.makedirs("data", exist_ok=True)

# Round occupancy values to 2 decimal places
hourly_summary["average_occupancy"] = (
    hourly_summary["average_occupancy"].round(2)
)

# Export hourly average occupancy to CSV
hourly_summary.to_csv(
    "data/hourly_average_occupancy.csv",
    index=False
)

print("\nHourly average occupancy CSV saved successfully!")
