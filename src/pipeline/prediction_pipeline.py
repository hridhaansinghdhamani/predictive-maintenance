import sys
import joblib
import pandas as pd

from src.logger import logging
from src.exception import CustomException

from src.constants import (
    PREPROCESSOR_FILE_PATH,
    TRAINED_MODEL_FILE_PATH
)


class PredictPipeline:

    def __init__(self):

        try:

            logging.info(
                "Loading Preprocessor..."
            )

            self.preprocessor = joblib.load(
                PREPROCESSOR_FILE_PATH
            )

            logging.info(
                "Loading Trained Model..."
            )

            self.model = joblib.load(
                TRAINED_MODEL_FILE_PATH
            )

            logging.info(
                "Prediction Pipeline Loaded Successfully"
            )

        except Exception as e:

            raise CustomException(
                e,
                sys
            )

    def predict(self, features):

        try:

            transformed_data = (
                self.preprocessor.transform(
                    features
                )
            )

            prediction = self.model.predict(
                transformed_data
            )

            return prediction

        except Exception as e:

            raise CustomException(
                e,
                sys
            )

    def predict_probability(self, features):

        try:

            transformed_data = (
                self.preprocessor.transform(
                    features
                )
            )

            if hasattr(
                self.model,
                "predict_proba"
            ):

                probability = (
                    self.model.predict_proba(
                        transformed_data
                    )[0][1]
                )

                return probability

            return 0.0

        except Exception as e:

            raise CustomException(
                e,
                sys
            )


class CustomData:

    def __init__(

        self,

        Type,

        Air_temperature,

        Process_temperature,

        Rotational_speed,

        Torque,

        Tool_wear

    ):

        self.Type = Type
        self.Air_temperature = Air_temperature
        self.Process_temperature = Process_temperature
        self.Rotational_speed = Rotational_speed
        self.Torque = Torque
        self.Tool_wear = Tool_wear

    def get_data_as_dataframe(self):

        try:

            custom_data = {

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

            dataframe = pd.DataFrame(
                custom_data
            )

            logging.info(
                "Input DataFrame Created Successfully"
            )

            return dataframe

        except Exception as e:

            raise CustomException(
                e,
                sys
            )