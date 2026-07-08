from src.constants import (
    PROJECT_ROOT,
    RAW_DATA_DIR,
    PROCESSED_DATA_DIR,
    PREPROCESSOR_FILE_PATH,
    TRAIN_ARRAY_FILE_PATH,
    TEST_ARRAY_FILE_PATH,
    TRAINED_MODEL_FILE_PATH,
    MODEL_REPORT_FILE_PATH
)

from src.entity.config_entity import (
    DataIngestionConfig,
    DataValidationConfig,
    DataTransformationConfig,
    ModelTrainerConfig
)


class ConfigurationManager:

    def get_data_ingestion_config(self) -> DataIngestionConfig:

        return DataIngestionConfig(
            source_data_path=PROJECT_ROOT / "data" / "ai4i2020.csv",
            raw_data_path=RAW_DATA_DIR / "raw_data.csv",
            train_data_path=PROCESSED_DATA_DIR / "train.csv",
            test_data_path=PROCESSED_DATA_DIR / "test.csv"
        )


    def get_data_validation_config(self) -> DataValidationConfig:

        validation_report_path = (
            PROJECT_ROOT
            / "artifacts"
            / "data_validation"
            / "validation_report.txt"
        )

        validation_report_path.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        return DataValidationConfig(
            train_data_path=PROCESSED_DATA_DIR / "train.csv",
            test_data_path=PROCESSED_DATA_DIR / "test.csv",
            validation_report_path=validation_report_path
        )


    def get_data_transformation_config(self) -> DataTransformationConfig:

        PREPROCESSOR_FILE_PATH.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        TRAIN_ARRAY_FILE_PATH.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        return DataTransformationConfig(
            train_data_path=PROCESSED_DATA_DIR / "train.csv",
            test_data_path=PROCESSED_DATA_DIR / "test.csv",
            preprocessor_obj_file_path=PREPROCESSOR_FILE_PATH,
            train_arr_path=TRAIN_ARRAY_FILE_PATH,
            test_arr_path=TEST_ARRAY_FILE_PATH
        )


    def get_model_trainer_config(self) -> ModelTrainerConfig:

        TRAINED_MODEL_FILE_PATH.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        MODEL_REPORT_FILE_PATH.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        return ModelTrainerConfig(
            train_arr_path=TRAIN_ARRAY_FILE_PATH,
            test_arr_path=TEST_ARRAY_FILE_PATH,
            trained_model_file_path=TRAINED_MODEL_FILE_PATH,
            model_report_file_path=MODEL_REPORT_FILE_PATH
        )