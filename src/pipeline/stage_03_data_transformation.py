import sys

from src.logger import logging
from src.exception import CustomException
from src.config.configuration import ConfigurationManager
from src.components.data_transformation import DataTransformation


class DataTransformationTrainingPipeline:

    def __init__(self):
        pass

    def initiate_data_transformation(self):

        try:
            logging.info(
                "========== Data Transformation Started =========="
            )

            config = ConfigurationManager()

            transformation_config = (
                config.get_data_transformation_config()
            )

            transformation = DataTransformation(
                config=transformation_config
            )

            (
                train_arr,
                test_arr,
                preprocessor_path
            ) = transformation.initiate_data_transformation()

            logging.info(
                f"Train Array Shape : {train_arr.shape}"
            )

            logging.info(
                f"Test Array Shape : {test_arr.shape}"
            )

            logging.info(
                f"Preprocessor Saved At : {preprocessor_path}"
            )

            logging.info(
                "========== Data Transformation Completed =========="
            )

        except Exception as e:
            raise CustomException(e, sys)
