import pandas as pd
from loguru import logger

def load_data(file_path: str):
    logger.info(f"Reading {file_path}")
    if file_path.endswith(".csv"):
        return pd.read_csv(file_path)
    elif file_path.endswith(".json"):
        return pd.read_json(file_path)
    else:
        raise ValueError("Only CSV/JSON files supported")