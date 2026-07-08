from pathlib import Path

# ===========================
# Project Root
# ===========================

PROJECT_ROOT = Path.cwd()

# ===========================
# Data Directories
# ===========================

DATA_DIR = PROJECT_ROOT / "data"

RAW_DATA_DIR = DATA_DIR / "raw"

PROCESSED_DATA_DIR = DATA_DIR / "processed"

# ===========================
# Artifacts Directory
# ===========================

ARTIFACTS_DIR = PROJECT_ROOT / "artifacts"

DATA_VALIDATION_ARTIFACTS_DIR = (
    ARTIFACTS_DIR / "data_validation"
)

DATA_TRANSFORMATION_ARTIFACTS_DIR = (
    ARTIFACTS_DIR / "data_transformation"
)

# ===========================
# Data Transformation Files
# ===========================

PREPROCESSOR_FILE_PATH = (
    DATA_TRANSFORMATION_ARTIFACTS_DIR / "preprocessor.pkl"
)

TRAIN_ARRAY_FILE_PATH = (
    DATA_TRANSFORMATION_ARTIFACTS_DIR / "train.npy"
)

TEST_ARRAY_FILE_PATH = (
    DATA_TRANSFORMATION_ARTIFACTS_DIR / "test.npy"
)

# ===========================
# Model Trainer Files
# ===========================

MODEL_TRAINER_ARTIFACTS_DIR = (
    ARTIFACTS_DIR / "model_trainer"
)

TRAINED_MODEL_FILE_PATH = (
    MODEL_TRAINER_ARTIFACTS_DIR / "model.pkl"
)

MODEL_REPORT_FILE_PATH = (
    MODEL_TRAINER_ARTIFACTS_DIR / "model_report.json"
)  