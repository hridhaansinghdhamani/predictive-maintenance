import os
import sys

import pandas as pd
from sklearn.model_selection import train_test_split

from src.logger import logging
from src.exception import CustomException
from src.entity.config_entity import DataIngestionConfig


class DataIngestion:
    """
    Responsible for loading the dataset,
    splitting it into train/test sets,
    and saving the processed files.
    """

    def __init__(self, config: DataIngestionConfig):
        self.config = config

    def initiate_data_ingestion(self):
        """
        Executes the data ingestion pipeline.
        Reads the dataset, creates train/test splits,
        and saves them into the artifacts directory.
        """

        logging.info("Starting Data Ingestion")

        try:
            # Reading original dataset
            df = pd.read_csv(self.config.source_data_path)

            logging.info("Dataset loaded successfully")

            # Creating directory for processed data
            os.makedirs(
                self.config.train_data_path.parent,
                exist_ok=True
            )

            # Creating directory for raw data
            os.makedirs(
                self.config.raw_data_path.parent,
                exist_ok=True
            )

            # Saving raw dataset
            df.to_csv(
                self.config.raw_data_path,
                index=False
            )

            logging.info("Raw dataset saved successfully")

            # Train-Test Split
            train_set, test_set = train_test_split(
                df,
                test_size=0.2,
                random_state=42
            )

            # Saving train dataset
            train_set.to_csv(
                self.config.train_data_path,
                index=False
            )

            # Saving test dataset
            test_set.to_csv(
                self.config.test_data_path,
                index=False
            )

            logging.info(
                "Train and test datasets saved successfully"
            )

            return (
                self.config.train_data_path,
                self.config.test_data_path
            )

        except Exception as e:
            logging.error(
                "Error occurred during data ingestion"
            )
            raise CustomException(e, sys)