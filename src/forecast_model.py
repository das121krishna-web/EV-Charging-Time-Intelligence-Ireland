# AI assistance: Helped with writing and structuring the code.
# Purpose: Prepares time-based features and future occupancy targets.
# My work: Loading the CSV dataset and checking its rows, columns and records.

import pandas as pd


df = pd.read_csv("data/model_training_data.csv")

df["collection_time"] = pd.to_datetime(
    df["collection_time"],
    utc=True
)


df = df.sort_values("collection_time").reset_index(drop=True)


print("Dataset loaded successfully!")

print("\nDataset shape:")
print(df.shape)

print("\nDataset columns:")
print(df.columns.tolist())

print("\nFirst five observations:")
print(df.head())


# Create time-based features

df["local_time"] = df["collection_time"].dt.tz_convert(
    "Europe/Dublin"
)

df["hour"] = df["local_time"].dt.hour

df["day_of_week"] = df["local_time"].dt.day_of_week

# Previous recorded occupancy
df["current_occupancy"] = df["overall_occupancy"]

# Time difference between observations
df["hours_since_previous"] = (
    df["collection_time"].diff().dt.total_seconds() / 3600
)

# Display the engineered features
print("\nEngineered features:")
print(
    df[[
    "collection_time",
    "hour",
    "day_of_week",
    "current_occupancy",
    "hours_since_previous",
    "overall_occupancy"
]].head(10)
)

# STEP 3: Create the future occupancy target

# Get the occupancy from the next recorded observation
df["future_occupancy"] = df["overall_occupancy"].shift(-1)

# Calculate the number of hours until that observation
df["hours_until_next"] = (
    df["collection_time"].shift(-1) - df["collection_time"]
).dt.total_seconds() / 3600

# Check whether the next observation is approximately 5 hours later
# We allow a tolerance of 1 hour (4 to 6 hours)
df["valid_5h_target"] = df["hours_until_next"].between(4, 6)

# Display the results
print("\n--- FIVE-HOUR TARGET PREPARATION ---")

print(
    df[[
        "collection_time",
        "overall_occupancy",
        "future_occupancy",
        "hours_until_next",
        "valid_5h_target"
    ]]
)

# Count the available target examples
valid_count = df["valid_5h_target"].sum()

print("\nValid approximate five-hour target examples:", valid_count)


# STEP 4: Check usable training examples

feature_columns = [
    "hour",
    "day_of_week",
    "current_occupancy"
]

# Keep only observations with a valid future target
candidates = df[df["valid_5h_target"]].copy()

print("\n--- TRAINING DATA CHECK ---")

print("Approximate five-hour examples:", len(candidates))

print("\nMissing feature values:")
print(candidates[feature_columns].isnull().sum())

# Remove rows with missing feature values
training_data = candidates.dropna(
    subset=feature_columns + ["future_occupancy"]
)

print("\nUsable training examples:", len(training_data))

# STEP 6: Analyse collection intervals

print("\n--- COLLECTION INTERVAL ANALYSIS ---")

print(df["hours_until_next"].describe())

print("\nCollection intervals:")
print(df["hours_until_next"].value_counts().sort_index())