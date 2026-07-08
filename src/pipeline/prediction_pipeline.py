import sys
import pandas as pd
import joblib

from src.logger import logging
from src.exception import CustomException

from src.constants import (
    PREPROCESSOR_FILE_PATH,
    TRAINED_MODEL_FILE_PATH
)


class CustomData:

    def __init__(
        self,
        Type: str,
        Air_temperature: float,
        Process_temperature: float,
        Rotational_speed: float,
        Torque: float,
        Tool_wear: float
    ):

        self.Type = Type
        self.Air_temperature = Air_temperature
        self.Process_temperature = Process_temperature
        self.Rotational_speed = Rotational_speed
        self.Torque = Torque
        self.Tool_wear = Tool_wear


    def get_data_as_dataframe(self):

        try:

            logging.info(
                "Converting input data into dataframe"
            )

            custom_data_input_dict = {

                "Type": [
                    self.Type
                ],

                "Air temperature [K]": [
                    self.Air_temperature
                ],

                "Process temperature [K]": [
                    self.Process_temperature
                ],

                "Rotational speed [rpm]": [
                    self.Rotational_speed
                ],

                "Torque [Nm]": [
                    self.Torque
                ],

                "Tool wear [min]": [
                    self.Tool_wear
                ]
            }


            return pd.DataFrame(
                custom_data_input_dict
            )


        except Exception as e:
            raise CustomException(e, sys)



class PredictPipeline:


    def __init__(self):
        pass


    def predict(self, features):

        try:

            logging.info(
                "Loading preprocessing object"
            )

            preprocessor = joblib.load(
                PREPROCESSOR_FILE_PATH
            )


            logging.info(
                "Loading trained model"
            )

            model = joblib.load(
                TRAINED_MODEL_FILE_PATH
            )


            logging.info(
                "Applying preprocessing"
            )

            data_scaled = (
                preprocessor
                .transform(features)
            )


            logging.info(
                "Generating prediction"
            )

            prediction = (
                model
                .predict(data_scaled)
            )


            return prediction


        except Exception as e:
            raise CustomException(e, sys)
        
    def predict_probability(self, features):

        try:

            logging.info(
                "Generating prediction probability"
            )

            preprocessor = joblib.load(
                PREPROCESSOR_FILE_PATH
            )

            model = joblib.load(
                TRAINED_MODEL_FILE_PATH
            )


            data_scaled = (
                preprocessor
                .transform(features)
            )


            probability = (
                model
                .predict_proba(data_scaled)
            )


            return probability[0][1]


        except Exception as e:
            raise CustomException(e, sys)    