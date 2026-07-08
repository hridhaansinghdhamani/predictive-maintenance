import os
from pathlib import Path

# Project Root Directory
PROJECT_ROOT = Path(__file__).resolve().parents[2]

# Artifact Directory
ARTIFACT_DIR = PROJECT_ROOT / "artifacts"

# Data Directories
RAW_DATA_DIR = ARTIFACT_DIR / "raw"
PROCESSED_DATA_DIR = ARTIFACT_DIR / "processed"

# Model Directory
MODEL_DIR = ARTIFACT_DIR / "models"

# Log Directory
LOG_DIR = PROJECT_ROOT / "logs"