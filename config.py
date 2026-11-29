
from pathlib import Path

# Project root
BASE_DIR = Path(__file__).resolve().parent

# Directories
DATA_DIR = BASE_DIR / "data"
MODEL_DIR = BASE_DIR / "models"
ARTIFACT_DIR = BASE_DIR / "artifacts"
OUTPUT_DIR = BASE_DIR / "outputs"

# Dataset
DEFAULT_DATASET_PATH = DATA_DIR / "CICIDS2017.csv"
TARGET_COLUMN = "Label"

# Reproducibility
RANDOM_STATE = 42
TEST_SIZE = 0.20

# Model configuration
MODEL_NAMES = [
    "random_forest_baseline",
    "random_forest_weighted",
    "random_forest_smote",
    "logistic_regression_baseline",
    "logistic_regression_weighted",
    "logistic_regression_smote",
]

# Training
DEFAULT_MODEL = "best"

# Sampling configuration
SMOTE_DEFAULT_K_NEIGHBORS = 5
