# AI assistance: Helped with writing and structuring the code.
# Purpose: Extracts hourly occupancy data from Supabase and prepares a CSV dataset.
# My work: Dataset validation, including missing-value and duplicate checks.

import os
import pandas as pd
import psycopg

database_url = os.getenv("SUPABASE_DB_URL")

if not database_url:
    raise ValueError("SUPABASE_DB_URL is not configured")

query = """
SELECT
    DATE_TRUNC('hour', collected_at) AS collection_time,
    COUNT(DISTINCT station_id) AS stations_observed,
    SUM(occupied) AS occupied_chargers,
    SUM(total_chargers) AS total_chargers,
    ROUND(
        SUM(occupied)::NUMERIC
        / NULLIF(SUM(total_chargers), 0) * 100,
        2
    ) AS overall_occupancy
FROM public.availability_observations
GROUP BY DATE_TRUNC('hour', collected_at)
ORDER BY collection_time;
"""

with psycopg.connect(database_url) as connection:
    with connection.cursor() as cursor:
        cursor.execute(query)
        records = cursor.fetchall()
        columns = [column.name for column in cursor.description]



df = pd.DataFrame(records, columns=columns)
df["overall_occupancy"] = pd.to_numeric(
    df["overall_occupancy"],
    errors="coerce"
)

output_path = "data/model_training_data.csv"
df.to_csv(output_path, index=False)

print("Data extraction completed!")
print("Dataset shape:", df.shape)
print(df.head())
print("Saved to:", output_path)

print("\n--- DATASET INFORMATION ---")
df.info()

print("\n--- MISSING VALUES ---")
print(df.isnull().sum())

print("\n--- DUPLICATE TIMESTAMPS ---")
print(df["collection_time"].duplicated().sum())

df["collection_time"] = pd.to_datetime(df["collection_time"])

df = df.sort_values("collection_time")

df["hours_since_previous"] = (
    df["collection_time"].diff().dt.total_seconds() / 3600
)

print("\n--- COLLECTION TIME GAPS ---")
print(df[["collection_time", "hours_since_previous"]])

print("\n--- OCCUPANCY SUMMARY ---")
print(df["overall_occupancy"].describe())

#Missing-value check: identifies incomplete records.
#Duplicate check: prevents repeated collection batches from distorting the dataset.
#Time-gap check: tells us whether observations are frequent enough for a five-hour forecast.
#Occupancy summary: shows the distribution and range of our prediction target.

df = pd.DataFrame(records, columns=columns)


df["overall_occupancy"] = pd.to_numeric(
    df["overall_occupancy"],
    errors="coerce"
)

print("\n--- UPDATED DATA TYPES ---")
print(df.dtypes)


print("\n--- OCCUPANCY STATISTICS ---")
print(df["overall_occupancy"].describe())


df["local_time"] = df["collection_time"].dt.tz_convert(
    "Europe/Dublin"
)


df["local_hour"] = df["local_time"].dt.hour
df["day_of_week"] = df["local_time"].dt.day_of_week


df["hours_since_previous"] = (
    df["collection_time"].diff().dt.total_seconds() / 3600
)

print("\n--- ENGINEERED FEATURES ---")
print(
    df[
        [
            "local_time",
            "local_hour",
            "day_of_week",
            "hours_since_previous",
            "overall_occupancy"
        ]
    ].to_string(index=False)
)


df["hours_until_next"] = (
    df["collection_time"].shift(-1) - df["collection_time"]
).dt.total_seconds() / 3600


df["near_five_hour_target"] = df["hours_until_next"].between(3, 7)

print("\n--- FIVE-HOUR FORECAST FEASIBILITY ---")
print(df[["collection_time", "hours_until_next",
          "near_five_hour_target"]].to_string(index=False))

print(
    "\nPotential five-hour target pairs:",
    df["near_five_hour_target"].sum()
)


df = df.sort_values("collection_time").reset_index(drop=True)


df["hours_until_next"] = (
    df["collection_time"].shift(-1) - df["collection_time"]
).dt.total_seconds() / 3600


print(df[["collection_time", "hours_until_next"]])


valid_pairs = df[
    df["hours_until_next"].between(4, 6)
]

print("\nObservations with a 4–6 hour gap:", len(valid_pairs))
