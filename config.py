"""Global configuration — paths, defaults.

Override via environment variables when running on a different machine:
    export DATA_ROOT=/path/to/data
    export RESULTS_ROOT=/path/to/results
"""
import os
from pathlib import Path

# Project root (this file's directory)
PROJECT_ROOT = Path(__file__).parent.resolve()

# Data paths
DATA_ROOT = Path(os.environ.get("DATA_ROOT", PROJECT_ROOT / "data"))
UCR_PATH = DATA_ROOT / "UCR"
UEA_PATH = DATA_ROOT / "UEA"
FORECAST_PATH = DATA_ROOT / "forecast"
ANOMALY_PATH = DATA_ROOT / "anomaly"

# Output paths
RESULTS_ROOT = Path(os.environ.get("RESULTS_ROOT", PROJECT_ROOT / "results"))
ANALYSIS_ROOT = PROJECT_ROOT / "analysis"

# Splits (dataset selection)
SPLITS_DIR = PROJECT_ROOT / "splits"

# Defaults (override via CLI args)
DEFAULT_SEEDS = [42, 43, 44]
DEFAULT_BATCH_SIZE = 16
DEFAULT_EPOCHS = 200
