import pandas as pd
from loguru import logger

def clean_names(df: pd.DataFrame, column: str) -> pd.DataFrame:
    """collapse multiple spaces and convert to title case"""
    df[column] = df[column].str.strip()
    df[column] = df[column].str.replace(r'\s+', ' ', regex=True)
    df[column] = df[column].str.title()
    
    return df

def convert_dates(df: pd.DataFrame, column: str):
    df[column] = pd.to_datetime(df[column], errors='coerce').dt.tz_localize('UTC')
    return df

def validate_schema(df: pd.DataFrame, required_columns: list):
    """Remove rows with missing important info"""
    initial_count = len(df)
    df = df.dropna(subset=required_columns)
    logger.warning(f"Removed {initial_count - len(df)} invalid rows")
    return df

def transform_catalog(catalog_df: pd.DataFrame):
    catalog_df = clean_names(catalog_df, "name")
    catalog_df = convert_dates(catalog_df, "created_at")
    return validate_schema(catalog_df, ["catalog_id", "name"])

def transform_product(product_df: pd.DataFrame):
    product_df = clean_names(product_df, "name")
    product_df = convert_dates(product_df, "updated_at")
    return validate_schema(product_df, ["product_id", "price", "catalog_id"])