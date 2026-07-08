import sys
import json
import joblib
import numpy as np

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score
)

from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import (
    RandomForestClassifier,
    GradientBoostingClassifier
)

from src.logger import logging
from src.exception import CustomException


class ModelTrainer:

    def __init__(self, config):
        self.config = config


    def evaluate_model(
            self,
            y_true,
            y_pred,
            y_prob
    ):

        try:

            return {

                "accuracy":
                    accuracy_score(
                        y_true,
                        y_pred
                    ),

                "precision":
                    precision_score(
                        y_true,
                        y_pred,
                        zero_division=0
                    ),

                "recall":
                    recall_score(
                        y_true,
                        y_pred,
                        zero_division=0
                    ),

                "f1_score":
                    f1_score(
                        y_true,
                        y_pred,
                        zero_division=0
                    ),

                "roc_auc":
                    roc_auc_score(
                        y_true,
                        y_prob
                    )
            }


        except Exception as e:

            raise CustomException(
                e,
                sys
            )


    def train_model(self):

        try:

            logging.info(
                "Starting Model Training"
            )


            train_array = np.load(
                self.config.train_arr_path
            )

            test_array = np.load(
                self.config.test_arr_path
            )


            X_train = train_array[:, :-1]
            y_train = train_array[:, -1]


            X_test = test_array[:, :-1]
            y_test = test_array[:, -1]



            models = {

                "Logistic Regression":
                    LogisticRegression(
                        max_iter=1000
                    ),


                "Random Forest":
                    RandomForestClassifier(
                        n_estimators=100,
                        random_state=42
                    ),


                "Gradient Boosting":
                    GradientBoostingClassifier(
                        random_state=42
                    )
            }



            model_report = {}

            best_model = None
            best_model_name = None
            best_score = 0



            for model_name, model in models.items():


                logging.info(
                    f"Training {model_name}"
                )


                model.fit(
                    X_train,
                    y_train
                )


                y_pred = model.predict(
                    X_test
                )


                y_prob = model.predict_proba(
                    X_test
                )[:, 1]


                metrics = self.evaluate_model(
                    y_test,
                    y_pred,
                    y_prob
                )


                model_report[model_name] = metrics



                logging.info(
                    f"{model_name} ROC-AUC : {metrics['roc_auc']}"
                )


                if metrics["roc_auc"] > best_score:

                    best_score = (
                        metrics["roc_auc"]
                    )

                    best_model = model
                    best_model_name = model_name



            logging.info(
                f"Best Model Selected : {best_model_name}"
            )


            joblib.dump(
                best_model,
                self.config.trained_model_file_path
            )


            final_report = {

                "best_model":
                    best_model_name,

                "best_roc_auc":
                    best_score,

                "model_metrics":
                    model_report
            }



            with open(
                self.config.model_report_file_path,
                "w"
            ) as file:

                json.dump(
                    final_report,
                    file,
                    indent=4
                )


            logging.info(
                "Model saved successfully"
            )


            logging.info(
                "Model Training Completed Successfully"
            )


            return final_report



        except Exception as e:

            raise CustomException(
                e,
                sys
            )