import sys

from src.logger import logging
from src.exception import CustomException

from src.pipeline.stage_01_data_ingestion import (
    DataIngestionTrainingPipeline
)

from src.pipeline.stage_02_data_validation import (
    DataValidationTrainingPipeline
)

from src.pipeline.stage_03_data_transformation import (
    DataTransformationTrainingPipeline
)

from src.pipeline.stage_04_model_trainer import (
    ModelTrainerTrainingPipeline
)


if __name__ == "__main__":

    try:
        print("=" * 60)
        print("🚀 Training Pipeline Started")
        print("=" * 60)

        logging.info(
            "========== Training Pipeline Started =========="
        )

        ingestion = DataIngestionTrainingPipeline()
        ingestion.initiate_data_ingestion()

        print("✅ Data Ingestion Completed")

        validation = DataValidationTrainingPipeline()
        validation.initiate_data_validation()

        print("✅ Data Validation Completed")


        transformation = DataTransformationTrainingPipeline()
        transformation.initiate_data_transformation()

        print("✅ Data Transformation Completed")

        model_training = ModelTrainerTrainingPipeline()
        model_training.initiate_model_training()

        print("✅ Model Training Completed")


        logging.info(
            "========== Training Pipeline Completed =========="
        )

        print("=" * 60)
        print("🎉 Training Pipeline Completed Successfully")
        print("=" * 60)

    except Exception as e:
        logging.exception(e)
        raise CustomException(e, sys)