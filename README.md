Copy the entire Markdown below and paste it directly into your GitHub repository's `README.md` file.

# **EV Charging Time Intelligence – Dublin, Ireland**

A Python-based data engineering and analysis project focused on electric vehicle (EV) charging stations in Dublin, Ireland.

The project collects public charging-station information and availability data, processes timestamped observations, stores the data in a Supabase PostgreSQL database, and analyses charging occupancy.

## **1. Project Overview**

### **Core Objectives**

1. **Five-hour occupancy prediction:** Predict EV charging-station occupancy for the next five hours.
2. **Busiest-hour identification:** Identify the busiest hour of the day using historical occupancy observations.

The current implementation focuses on data collection, cleaning, database storage and historical analysis. Predictive modelling is planned for the next development stage.

## Data Workflow

The project follows a five-stage data pipeline:

1. **Data Collection:** OpenChargeMap collects charging station details, while TomTom retrieves charging availability information.

2. **Data Storage:** Raw station information and timestamped availability observations are saved as CSV files.

3. **Data Cleaning:** Python and Pandas clean the data, check missing values and duplicates, and calculate occupancy percentage.

4. **Database Integration:** Cleaned station and availability records are imported into Supabase PostgreSQL.

5. **Data Analysis:** Historical occupancy is grouped by Dublin local hour to identify the busiest charging hour.

### Future Development
Historical observations will be used to develop a machine learning model that predicts charging station occupancy for the next five hours.



## **2. Data Sources**

### **OpenChargeMap (OCM) API**

Used to collect public EV charging-station information, including:

- Station name and ID
- Location and coordinates
- Connector information
- Charging power

### **TomTom API**

Used to retrieve EV charging-station search results and availability data, including:

- EV charging-station search results
- Available chargers
- Occupied chargers
- Reserved chargers
- Out-of-service chargers
- Total charger capacity
- Timestamped availability observations

**Note:** OCM and TomTom are currently collected separately. Record-level matching and combining of their station records still require validation.

### **Supabase**

Supabase provides the hosted PostgreSQL database used to store station information and availability observations.

**Project URL:** [https://ghrbzjasehvhhpyifzpi.supabase.co](https://ghrbzjasehvhhpyifzpi.supabase.co?utm_source=chatgpt.com)

## **3. Technologies Used**

| Technology        | Purpose                        |
| ----------------- | ------------------------------ |
| Python            | Data collection and processing |
| Pandas            | Data cleaning and analysis     |
| Requests          | API integration                |
| PostgreSQL        | Relational database            |
| Supabase          | Hosted database                |
| OpenChargeMap API | Station information            |
| TomTom API        | Charging availability          |
| GitHub            | Version control                |
| GitHub Actions    | Automated collection workflows |
| GitHub Codespaces | Development environment        |

## **4. Project Structure**

```
EV-Charging-Time-Intelligence-Ireland/
│
├── .github/
│   └── workflows/
│
├── data/
│   ├── station_information.csv
│   ├── availability_observations_v2.csv
│   ├── cleaned_availability_observations_v2.csv
│   └── hourly_average_occupancy.csv
│
├── database/
│   └── schema.sql
│
├── src/
│   ├── ocm_collector.py
│   ├── tomtom_collector.py
│   ├── data_cleaner.py
│   ├── database_import.py
│   ├── busiest_hour.py
│   ├── extract_model_data.py
│   └── forecast_model.py
│
├── main.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## **5. Data Collection**

The project uses two Python collectors to retrieve information from external APIs.

### **OpenChargeMap Collector**

The `ocm_collector.py` script:

- Connects to the OpenChargeMap API.
- Retrieves public charging-station information.
- Saves collected records to `data/station_information.csv`.

### **TomTom Collector**

The `tomtom_collector.py` script:

- Searches for EV charging stations around Dublin.
- Retrieves availability references.
- Requests charger availability information.
- Saves timestamped observations to `data/availability_observations_v2.csv`.

GitHub Actions workflow files are configured to support automated collection.

## **6. Data Cleaning and Processing**

The `data_cleaner.py` script uses Pandas to prepare collected availability observations.

The process includes:

- Reading the raw CSV file.
- Checking missing and invalid values.
- Identifying duplicate records.
- Preparing consistent data fields.
- Calculating occupancy percentage.
- Exporting the cleaned dataset.

Cleaned output:

`data/cleaned_availability_observations_v2.csv`

### **Occupancy Calculation**

```
occupancy_percentage = (    occupied / total_chargers) * 100
```

A valid, non-zero total charger count is required for this calculation.

## **7. Database Integration**

Supabase PostgreSQL is used to store station information and availability observations.

### **Stations Table**

| Column       | Description                   |
| ------------ | ----------------------------- |
| station_id   | Primary key                   |
| station_name | Charging-station name         |
| operator     | Station operator              |
| county       | County                        |
| latitude     | Geographic latitude           |
| longitude    | Geographic longitude          |
| data_source  | Source of station information |

### **Availability Observations Table**

| Column               | Description             |
| -------------------- | ----------------------- |
| id                   | Generated primary key   |
| station_id           | Station reference       |
| collected_at         | Observation timestamp   |
| available            | Available chargers      |
| occupied             | Occupied chargers       |
| reserved             | Reserved chargers       |
| out_of_service       | Chargers out of service |
| unknown              | Unknown charger status  |
| total_chargers       | Total charger capacity  |
| occupancy_percentage | Calculated occupancy    |

The `database_import.py` script:

- Reads the cleaned CSV file.
- Imports station records.
- Inserts availability observations.
- Checks existing station and timestamp combinations to prevent duplicate imports.

## **8. Time-Based Data Transformation**

The `busiest_hour.py` script performs historical occupancy analysis.

The main steps are:

1. Convert UTC timestamps into Dublin local time using `Europe/Dublin`.
2. Extract the local hour from each timestamp.
3. Group observations by hour.
4. Calculate average occupancy.
5. Identify the hour with the highest observed average.
6. Export results to `data/hourly_average_occupancy.csv`.

## **9. Latest Implementation Results**

The following results were obtained during the latest successful pipeline execution documented for the project.

| Process                            | Result |
| ---------------------------------- | ------ |
| OCM station records retrieved      | 100    |
| TomTom search results              | 100    |
| Successful availability responses  | 92     |
| Failed availability responses      | 0      |
| Cleaned observations analysed      | 3,831  |
| New database observations inserted | 92     |
| Pipeline stages completed          | 5      |

### **Busiest-Hour Finding**

- **Busiest observed hour:** 13:00 (1 PM)
- **Average occupancy:** 26.9%
- **Days observed at this hour:** 1

This is an initial finding based on available observations. More historical data is required to establish a reliable recurring daily pattern.

## **10. Running the Project**

### **Step 1: Clone the Repository**

```
git clone https://github.com/das121krishna-web/EV-Charging-Time-Intelligence-Ireland.git
```

### **Step 2: Open the Project Directory**

```
cd EV-Charging-Time-Intelligence-Ireland
```

### **Step 3: Create a Virtual Environment**

```
python -m venv .venv
```

Activate it:

```
source .venv/bin/activate
```

For Windows PowerShell:

```
.venv\Scripts\Activate.ps1
```

### **Step 4: Install Dependencies**

```
pip install -r requirements.txt
```

### **Step 5: Configure Environment Variables**

Create a `.env` file containing the required API credentials and database connection details.

```
OCM_API_KEY=your_openchargemap_api_key
TOMTOM_API_KEY=your_tomtom_api_key
SUPABASE_DB_URL=your_supabase_postgresql_connection_string
```

**Important:** Never upload `.env` or expose API keys, database passwords or Supabase service-role keys on GitHub.

### **Step 6: Run the Complete Pipeline**

```
python main.py
```

The main script executes the following stages:

1. OpenChargeMap collection
2. TomTom collection
3. Data cleaning
4. Supabase database import
5. Busiest-hour analysis

A successful execution ends with:

```
PIPELINE COMPLETED SUCCESSFULLY
```

## **11. Automation**

GitHub Actions is used to support automated data collection.

Workflow files are stored under:

```
.github/workflows/
```

The workflows support scheduled execution of the data collection process.

The actual schedule, required secrets and successful execution should be verified in the GitHub Actions configuration and run history.

## **12. My Project Contributions**

My involvement in the project includes:

- Setting up and managing the GitHub repository and Codespaces.
- Registering and configuring the TomTom and OpenChargeMap APIs.
- Managing API keys and environment variables.
- Running and monitoring automated collection workflows.
- Testing the Supabase database connection.
- Checking CSV files, dataset structure and missing values.(With AI Intergation)
- Reviewing Dublin time-zone conversion and occupancy calculations.
- Verifying hourly aggregation and generated outputs.
- Reviewing individual code sections to understand their purpose.

The Python files also contain annotations describing each script's purpose and identifying AI assistance and the sections reviewed or worked on.

## **13. AI Assistance and Transparency**

AI tools were used as development support for:

- Understanding Python and Pandas.
- Supporting API integration.
- Developing and reviewing code sections.
- Debugging errors.
- Database connectivity and SQL.
- Data cleaning and transformation.

The code was reviewed and tested during development. AI assistance is acknowledged in the individual Python files, with attention given to understanding the implementation.

## **14. Current Limitations**

- OCM and TomTom station records have not yet been fully matched and validated.
- More historical availability observations are required.
- The current busiest-hour result has limited observation coverage.
- API responses may not represent every charging station in Dublin.
- Predictive modelling has not yet been completed.
- Availability observations are time-specific and do not guarantee that a charger will still be free when a driver arrives.

## **15. Future Development**

The next stage will focus on the two core objectives.

### **Objective 1: Five-Hour Occupancy Prediction**

- Prepare a larger historical time-series dataset.
- Engineer suitable time-based and historical features.
- Develop and compare machine learning models.
- Evaluate prediction performance using appropriate metrics.
- Use chronological training and testing.

### **Objective 2: Busiest-Hour Identification**

- Collect observations across more days and stations.
- Improve hourly occupancy aggregation.
- Identify the busiest hour using stronger historical evidence.

## **16. Conclusion**

The project has established a data pipeline for collecting, cleaning, storing and analysing EV charging availability information in Dublin.

The current implementation demonstrates API integration, Python-based data processing, Supabase database storage and historical hourly occupancy analysis.

The initial analysis identified 13:00 as the busiest observed hour, with an average occupancy of 26.9%. This result is preliminary because only one day was observed at that hour.

This work provides the foundation for developing five-hour occupancy prediction and more reliable busiest-hour identification in the next stage.

## **17. Project Links**

Absolutely. Add this section to your GitHub README.md. I've also updated your README file with these official API links.
API Documentation and Resources
1. OpenChargeMap API
- Official website: https://openchargemap.org/
- API documentation: https://openchargemap.io/develop/api
- API base URL: https://api.openchargemap.io/v3
- API key registration: https://openchargemap.org/profile
2. TomTom API
- Developer portal: https://developer.tomtom.com/
- EV Charging Stations Availability API: https://docs.tomtom.com/ev-charging-stations-availability-api/documentation/ev-charging-stations-availability-api/ev-charging-stations-availability
- EV Search API documentation: https://docs.tomtom.com/ev-search-api/documentation/product-information/introduction
- API key management: https://developer.tomtom.com/user/me/apps
3. Supabase
- Official website: https://supabase.com/
- Project dashboard: https://supabase.com/dashboard/project/ghrbzjasehvhhpyifzpi
- PostgreSQL connection documentation: https://supabase.com/docs/guides/database/connecting-to-postgres
- Project URL: https://ghrbzjasehvhhpyifzpi.supabase.co
These are the official documentation and service links.
