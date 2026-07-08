import sys
import joblib
import numpy as np
import pandas as pd

from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler, OneHotEncoder

from src.logger import logging
from src.exception import CustomException


class DataTransformation:

    def __init__(self, config):
        self.config = config

    def get_data_transformer_object(self):
        try:
            logging.info("Creating preprocessing object")

            numerical_columns = [
                "Air temperature [K]",
                "Process temperature [K]",
                "Rotational speed [rpm]",
                "Torque [Nm]",
                "Tool wear [min]"
            ]

            categorical_columns = ["Type"]

            numerical_pipeline = Pipeline(
                steps=[
                    ("imputer", SimpleImputer(strategy="median")),
                    ("scaler", StandardScaler())
                ]
            )

            categorical_pipeline = Pipeline(
                steps=[
                    ("imputer", SimpleImputer(strategy="most_frequent")),
                    ("onehot", OneHotEncoder(handle_unknown="ignore"))
                ]
            )

            preprocessor = ColumnTransformer(
                transformers=[
                    ("num", numerical_pipeline, numerical_columns),
                    ("cat", categorical_pipeline, categorical_columns)
                ]
            )

            return preprocessor

        except Exception as e:
            raise CustomException(e, sys)

    def initiate_data_transformation(self):
        try:
            logging.info("Starting Data Transformation")

            train_df = pd.read_csv(self.config.train_data_path)
            test_df = pd.read_csv(self.config.test_data_path)

            target_column = "Machine failure"

            drop_columns = [
                "UDI",
                "Product ID",
                "TWF",
                "HDF",
                "PWF",
                "OSF",
                "RNF",
                target_column
            ]

            X_train = train_df.drop(columns=drop_columns)
            y_train = train_df[target_column]

            X_test = test_df.drop(columns=drop_columns)
            y_test = test_df[target_column]

            preprocessor = self.get_data_transformer_object()

            X_train = preprocessor.fit_transform(X_train)
            X_test = preprocessor.transform(X_test)

            if hasattr(X_train, "toarray"):
                X_train = X_train.toarray()
            if hasattr(X_test, "toarray"):
                X_test = X_test.toarray()

            train_arr = np.c_[X_train, y_train.to_numpy()]
            test_arr = np.c_[X_test, y_test.to_numpy()]

            joblib.dump(
                preprocessor,
                self.config.preprocessor_obj_file_path
            )

            np.save(self.config.train_arr_path, train_arr)
            np.save(self.config.test_arr_path, test_arr)

            logging.info("Data Transformation Completed Successfully")

            return (
                train_arr,
                test_arr,
                self.config.preprocessor_obj_file_path
            )

        except Exception as e:
            raise CustomException(e, sys)
