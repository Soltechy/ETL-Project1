import matplotlib.pyplot as plt
plt.style.use('seaborn-v0_8')
from extract import fetch_data
from transform import transform_data
from load import *
import logging

                        #LOGGING
logging.basicConfig(
    filename="../logs/gasleet_pipeline.log",
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)


def run_pipeline():
    logging.info("Pipeline execution started.")

#EXTRACT
    logging.info("Extracting data...")
    data = fetch_data()

    if data is None:
        logging.info("No data available.")
        return None

#TRANSFORM
    logging.info("Transforming data...")
    df = transform_data(data)
    logging.info("Transforming data completed...")

#LOAD
    logging.info("Loading data...")
    create_connection()

    connect = create_connection()
    insert_data(connect, df)
    logging.info("Loading data completed...")

    return df

run_pipeline()