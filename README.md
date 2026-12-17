
# EV Charging Time Intelligence System – Dublin, Ireland

## 1. Project Overview

The EV Charging Time Intelligence System is a data analysis project focused on electric vehicle (EV) charging stations in Dublin, Ireland.

The project aims to collect charging station information and availability data, process the collected information and analyse charging occupancy patterns.

The two main project objectives are:

1. Predict charging station occupancy for the next five hours.
2. Identify the busiest hour of the day.

The current development stage focuses on data collection, cleaning, preprocessing and transformation. Machine learning development is planned for the next stage.

---

## 2. Data Sources

### OpenChargeMap (OCM)

OpenChargeMap is used to collect charging station information, including:

- Station name and ID
- Address and location
- Latitude and longitude
- Connector types
- Charging power
- Operational connector information

### TomTom API

TomTom is used to collect charging station search results and availability information, including:

- Station identification
- Available chargers
- Occupied chargers
- Reserved chargers
- Out-of-service chargers
- Unknown charger status
- Total chargers
- Occupancy percentage

Both sources are currently collected separately. Matching and combining their records is still pending.

---

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Data collection and processing |
| Pandas | Data cleaning and analysis |
| PostgreSQL | Database management |
| Supabase | Hosted database |
| OpenChargeMap API | Station information |
| TomTom API | Charging availability |
| GitHub | Version control |
| GitHub Actions | Automated data collection |
| GitHub Codespaces | Development environment |

---

## 4. Project Structure

    EV-Charging-Time-Intelligence-Ireland/
    |
    |-- data/
    |   |-- station_information.csv
    |   |-- availability_observations.csv
    |   |-- availability_observations_v2.csv
    |   |-- cleaned_availability_observations.csv
    |   |-- cleaned_availability_observations_v2.csv
    |   |-- hourly_average_occupancy.csv
    |   |-- model_training_data.csv
    |
    |-- src/
    |   |-- ocm_collector.py
    |   |-- tomtom_collector.py
    |   |-- data_cleaner.py
    |   |-- database_import.py
    |   |-- busiest_hour.py
    |   |-- extract_model_data.py
    |   |-- forecast_model.py
    |
    |-- .github/
    |   |-- workflows/
    |
    |-- README.md

---

## 5. Data Collection

Two Python scripts are used to collect information from the external APIs.

### OpenChargeMap Collection

The `ocm_collector.py` script:

- Connects to the OpenChargeMap API.
- Retrieves EV charging station information.
- Extracts station and connector details.
- Saves the collected information into `station_information.csv`.

### TomTom Collection

The `tomtom_collector.py` script:

- Connects to the TomTom Search API.
- Retrieves charging station search results.
- Checks charging availability references.
- Retrieves live charging availability.
- Calculates available and occupied charger counts.
- Calculates occupancy percentage.
- Saves observations into `availability_observations_v2.csv`.

GitHub Actions workflows have been configured to automate the collection process. Both collection workflows have been executed successfully.

---

## 6. Database Integration

Supabase PostgreSQL is used to store and retrieve charging availability observations.

The `database_import.py` script:

- Reads the cleaned CSV file.
- Identifies unique charging stations.
- Inserts station information into the database.
- Imports charging availability observations.
- Checks existing records to avoid duplicate observations.

The database connection and data retrieval process have been tested successfully.

---

## 7. Data Cleaning and Preprocessing

The project uses Pandas to prepare the collected data.

The cleaning and validation process includes:

- Reading CSV files.
- Checking missing values.
- Checking dataset structure.
- Validating records.
- Preparing data for further analysis.

The cleaned availability dataset was verified with the following results:

| Description | Result |
|---|---:|
| Records | 3,555 |
| Columns | 10 |
| Missing values | 0 |

---

## 8. Data Transformations

The following transformations have been implemented or prepared:

### 8.1 Timestamp Conversion

UTC timestamps are converted into Dublin local time using the `Europe/Dublin` timezone.

### 8.2 Time Extraction

Date and hour information are extracted from collection timestamps.

### 8.3 Occupancy Calculation

Occupancy percentage is calculated using the number of occupied chargers and total chargers.

### 8.4 Hourly Aggregation

Observations are grouped by date and hour to calculate hourly occupancy.

### 8.5 Average Occupancy

Average occupancy is calculated across the observed collection batches for each hour.

### 8.6 Busiest Hour Identification

The hour with the highest observed average occupancy is identified.

### 8.7 CSV Export

The transformed hourly results are saved into:

`data/hourly_average_occupancy.csv`

The average occupancy values are rounded to two decimal places.

---

## 9. Dataset Validation

The following output files have been checked:

| Dataset | Records | Missing Values |
|---|---:|---:|
| Cleaned availability observations | 3,555 | 0 |
| Hourly average occupancy | 19 | 0 |
| Prepared model dataset | 18 | 0 |

The hourly dataset contains 19 observed hours and does not cover all 24 hours of the day.

The prepared model dataset contains 18 records. It requires more observations before reliable model training can be carried out.

---

## 10. Target Variable

The proposed target variable for overall charging occupancy prediction is:

`overall_occupancy`

It represents the percentage of occupied charging capacity.

For individual station-level predictions, `occupancy_percentage` may be considered as an alternative target variable.

The final forecasting dataset and target preparation will be reviewed before model development.

---

## 11. Python Scripts and Their Purpose

| Python File | Purpose |
|---|---|
| `ocm_collector.py` | Collects charging station information from OpenChargeMap |
| `tomtom_collector.py` | Collects charging station availability from TomTom |
| `data_cleaner.py` | Cleans and validates collected data |
| `database_import.py` | Imports cleaned records into Supabase |
| `busiest_hour.py` | Analyses hourly occupancy and identifies the busiest observed hour |
| `extract_model_data.py` | Extracts and prepares time-based data for forecasting |
| `forecast_model.py` | Contains forecasting-related model development code |

---

## 12. My Contributions

My involvement in the project includes:

- Setting up and managing the GitHub repository.
- Working with GitHub Codespaces.
- Registering for the TomTom and OpenChargeMap APIs.
- Configuring API keys and environment variables.
- Running and monitoring automated collection workflows.
- Testing the Supabase database connection.
- Running data collection and data cleaning scripts.
- Checking CSV files and their contents.
- Verifying missing values and dataset structure.
- Reviewing timestamp conversion into Dublin local time.
- Understanding occupancy percentage calculations.
- Reviewing hourly aggregation and CSV export.
- Checking the generated datasets.
- Learning and practising Python and Pandas operations.
- Reviewing individual code sections to understand their purpose.

The individual Python files also contain annotations identifying AI assistance, script purposes and the sections reviewed or worked on.

---

## 13. AI Assistance and Transparency

AI tools were used as development support throughout the project.

AI assistance included:

- Structuring and developing parts of the Python scripts.
- Supporting API integration.
- Helping with database connectivity and SQL queries.
- Identifying and fixing coding errors.
- Assisting with data cleaning and transformation.

- Explaining Python, Pandas and SQL concepts.
- Supporting debugging and output verification.

The code is being reviewed and tested to improve my understanding of the implementation.

AI assistance is acknowledged in the individual Python files. My aim is to understand the main processes and develop the ability to explain and demonstrate the sections I have worked on.

---

## 14. Current Limitations

The project is still under development.

The current limitations include:

- TomTom and OpenChargeMap records have not yet been confirmed as a combined dataset.
- More charging availability observations are required.
- The hourly dataset does not cover every hour of the day.
- Some hours have observations from only a small number of days.
- The prepared model dataset currently contains only 18 records.
- The busiest-hour finding should be treated as an observed result rather than a confirmed daily pattern.
- The complete end-to-end pipeline has not yet been independently verified.

---

## 15. Future Work

The next stage of development will focus on:

1. Matching and combining TomTom and OpenChargeMap station records.
2. Increasing the volume of collected observations.
3. Improving data coverage across different hours and days.
4. Preparing a larger time-series dataset.
5. Developing a five-hour occupancy forecasting model.
6. Comparing suitable machine learning algorithms.
7. Evaluating model performance using appropriate metrics.
8. Improving the reliability of busiest-hour analysis.

---

## 16. Conclusion

The project has established an initial foundation for collecting, storing, cleaning and analysing EV charging station data in Dublin.

The collection workflows, database connection, data cleaning process and hourly occupancy transformations have been implemented and individually tested.

The current work provides a foundation for combining the two data sources and developing machine learning models in the next stage of the project.

