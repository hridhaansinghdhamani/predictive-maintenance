import sys
import pandas as pd

from src.logger import logging
from src.exception import CustomException


class DataValidation:

    def __init__(self, config):
        self.config = config

    def validate_data(self) -> bool:

        try:

            logging.info("Starting Data Validation")

            train_df = pd.read_csv(self.config.train_data_path)
            test_df = pd.read_csv(self.config.test_data_path)

            validation_status = True
            report = []

            if train_df.empty:
                validation_status = False
                report.append("Train dataset is empty.")

            if test_df.empty:
                validation_status = False
                report.append("Test dataset is empty.")

            if list(train_df.columns) != list(test_df.columns):
                validation_status = False
                report.append("Train and Test columns do not match.")

            if validation_status:
                report.append("Data Validation Passed Successfully.")

            with open(self.config.validation_report_path, "w") as file:
                file.write("\n".join(report))

            logging.info("Data Validation Completed")

            return validation_status

        except Exception as e:
            raise CustomException(e, sys)

