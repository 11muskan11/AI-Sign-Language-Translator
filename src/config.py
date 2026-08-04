from pathlib import Path

# Root directory of the project
PROJECT_ROOT = Path(__file__).resolve().parent.parent
# Dataset paths
RAW_DATASET = PROJECT_ROOT / "dataset" / "raw" / "asl_alphabet_train"
LANDMARK_DATASET = PROJECT_ROOT / "dataset" / "landmarks"
# Model paths
MODEL_DIR = PROJECT_ROOT / "models"
# Output folder
OUTPUT_DIR = PROJECT_ROOT / "outputs"
# Create folders automatically
LANDMARK_DATASET.mkdir(parents=True, exist_ok=True)
MODEL_DIR.mkdir(parents=True, exist_ok=True)
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
