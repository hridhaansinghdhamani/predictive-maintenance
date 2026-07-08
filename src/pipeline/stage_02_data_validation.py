import sys

from src.logger import logging
from src.exception import CustomException
from src.config.configuration import ConfigurationManager
from src.components.data_validation import DataValidation


class DataValidationTrainingPipeline:

    def __init__(self):
        pass

    def initiate_data_validation(self):

        try:
            logging.info(
                ">>>>>>>>>> Stage Data Validation Started <<<<<<<<<<"
            )

            config = ConfigurationManager()

            data_validation_config = (
                config.get_data_validation_config()
            )

            data_validation = DataValidation(
                config=data_validation_config
            )

            status = data_validation.validate_data()

            logging.info(
                f"Validation Status : {status}"
            )

            logging.info(
                ">>>>>>>>>> Stage Data Validation Completed <<<<<<<<<<"
            )

        except Exception as e:
            raise CustomException(e, sys)