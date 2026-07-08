import sys

from src.logger import logging
from src.exception import CustomException

from src.config.configuration import ConfigurationManager
from src.components.model_trainer import ModelTrainer



class ModelTrainingPipeline:


    def __init__(self):
        pass



    def initiate_model_training(self):

        try:

            logging.info(
                "========== Model Training Started =========="
            )


            config = ConfigurationManager()


            model_trainer_config = (
                config.get_model_trainer_config()
            )


            model_trainer = ModelTrainer(
                config=model_trainer_config
            )


            model_report = (
                model_trainer.train_model()
            )


            logging.info(
                f"Model Report : {model_report}"
            )


            logging.info(
                "========== Model Training Completed =========="
            )


            return model_report



        except Exception as e:

            raise CustomException(
                e,
                sys
            )