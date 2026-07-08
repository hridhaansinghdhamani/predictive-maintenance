import sys

from src.logger import logging
from src.exception import CustomException
from src.config.configuration import ConfigurationManager
from src.components.data_ingestion import DataIngestion


class DataIngestionTrainingPipeline:

    def __init__(self):
        pass

    def initiate_data_ingestion(self):

        try:
            logging.info(
                "========== Data Ingestion Started =========="
            )

            config = ConfigurationManager()

            ingestion_config = config.get_data_ingestion_config()

            data_ingestion = DataIngestion(
                config=ingestion_config
            )

            train_path, test_path = (
                data_ingestion.initiate_data_ingestion()
            )

            logging.info(f"Train Path : {train_path}")
            logging.info(f"Test Path : {test_path}")

            logging.info(
                "========== Data Ingestion Completed =========="
            )

        except Exception as e:
            raise CustomException(e, sys)

