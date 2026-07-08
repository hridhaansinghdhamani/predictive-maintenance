from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class DataIngestionConfig:
    source_data_path: Path
    raw_data_path: Path
    train_data_path: Path
    test_data_path: Path


@dataclass(frozen=True)
class DataValidationConfig:
    train_data_path: Path
    test_data_path: Path
    validation_report_path: Path


@dataclass(frozen=True)
class DataTransformationConfig:
    train_data_path: Path
    test_data_path: Path
    preprocessor_obj_file_path: Path
    train_arr_path: Path
    test_arr_path: Path


@dataclass(frozen=True)
class ModelTrainerConfig:
    train_arr_path: Path
    test_arr_path: Path
    trained_model_file_path: Path
    model_report_file_path: Path

  