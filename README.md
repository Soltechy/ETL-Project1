GAS CONSUMPTION ETL

logs
├── .log    #Log pipeline events to track data flow and simplify the debugging process.
All logs are stored in the gasleet_pipeline.log

src/
├── extract.py     # Pulls raw data from CSV file
├── transform.py   # Cleans, normalises, and enriches data
├── load.py        # Writes processed data to database, PostgreSQL
├── utils.py       # Helper functions 
└── index.py       # Pipeline entry — run this

├── assets/                  # <--- For miscellaneous project files
│   ├── raw_data.csv
│   ├── urgency_chart.csv    # Saved table from analysis
│   └── insight.txt


DATA SOURCE
•	A CSV file containing 15 rows and 7 columns.

The Columns contain:
•	customer_id
•	name
•	cylinder_capacity
•	last_seen_weight
•	tare_weight
•	last_refill_date
•	created_at


# A) EXTRACTION : extract.py
This python file is written as a reusable function to be imported and executed by the main orchestration script (index.py). 
It includes logging to track data flow and will return None if no data is found, preventing downstream crashes.

## Execution Steps:
1. Import libraries: Bring in the required Python modules (like Pandas,dotenv,os and Logging). 
2. Initialize logging: Set up the log configuration to track data flow and ease debugging. 
3. Load environment variables: Fetch the file path securely from the .env file. 
4. Read the CSV file: Use Pandas to read the data from the file path. 
5. Extract and return data: Send the data to index.py (or return None if the file is missing/empty).



# B) TRANSFORMATION : transform.py
The transform.py file is responsible for cleaning, structuring, and modifying the extracted data. 
To keep the pipeline modular, specific data-cleaning logic is imported from the shared utils.py file.

## Execution Steps:
1. Import libraries: Load the required Python modules (pandas, dotenv, os, and logging).
2. Initialize logging: Configure the log settings to track the transformation progress and catch potential errors early.
3. Run the Transformation Pipeline: Execute a core function that processes the data through the following steps:
   * Load Data into a DataFrame: 
Use Pandas to transform the incoming data to DataFrame for manipulation.
   * Clean Data (utilizing helper functions from utils.py): 
Handle missing or invalid values, replace negative numbers with 0, and cap percentages at 100.
   * Enforce Data Types: 
Convert all columns to their correct, expected data types (e.g.numerics to float or int or dates).
   * Feature Engineering (Create New Columns): 
Generate calculated metrics to enrich the dataset, including:
    |gas_remaining    | 
    |tank_percentage  |
    |gaslevel_category|
    |days_since_refill|
    |urgency_score    |
    |refill_priority  |
    |risk_indicator   |


# C) LOAD : load.py
The load.py file handles writing the cleaned and processed data into the target PostgreSQL database.
To maintain security and keep the pipeline modular, all database credentials (host, username, password, port) are stored securely in and loaded from the environment file (.env).

## Execution Steps
1. Import libraries: Load the required Python modules (psycopg2 for PostgreSQL connectivity , dotenv, os, and logging).
2. Execute the load pipeline : Run a core function that pushes the transformed data into the database via the following operations:
   * Establish Database Connection : 
Utilize psycopg2 and the credentials fetched from the .env file to open a secure connection to the PostgreSQL database. 
   * Prepare the Cursor: 
Create a database cursor object to execute SQL commands from Python. 
   * Insert Data: 
Execute the INSERT statements to write the structured DataFrame records directly into the target PostgreSQL tables. 
   * Commit and Close: 
Commit the transaction to save the changes permanently and safely close the database connection.


# #D. Utils.py
The utils.py module acts as the shared helper library for the project. 
It contains isolated, reusable functions specifically written to clean and validate data (such as handling missing values 
or capping percentages) which are imported and utilized inside transform.py.

# E. Analysis: analysis.py
The analysis.py script focuses on consuming the processed data to extract business insights and generate visual reports. 
While it can optionally be referenced in the main pipeline, it typically runs independently after the data is loaded.
Key Business Questions Addressed: 
1.	Customer Count : How many customers are in the dataset?
2.	Critical Supply: Top 5 customers with lowest tank levels
3.	High Priority: Top 5 customers with the highest urgency scores.
4.	Volume Breakdown: Distribution of gas level categories across the dataset.
5.	Risk Assessment: Percentage of customers classified as "At Risk" due to low gas levels
6.	Tank Percentage Average: The average tank percentage across all users.

## VISUALIZATION
Using Matplotlib:
1.	Bar chart of Gas Level Categories
2.	Bar chart of Top 10 highest urgency customers
3.	Pie chart of Risk vs Safe customers
Each chart include:
•	Title
•	Axis labels

      
# F. Main Orchestration script : index.py
The index.py file serves as the central controller (orchestrator) for the entire project. 
It imports the core functions from the extraction, transformation, and loading phases to tie the independent scripts 
into a single, cohesive data pipeline.

## Execution Steps:
1. Import Modules & Dependencies: Load required Python libraries and import the functions from extract.py, transform.py, and load.py.
2. Initialize Central Logging: Configure system-wide log settings to monitor the overall ETL health, track performance metrics, and log failures.
3. Run the Pipeline: 
Execute a master controller function that sequentially drives the data through the pipeline stages:
   |Extract        |
   |Transform      |
   |Load           |
   |Run pipeline   |
4. Trigger Analysis (Optional).

