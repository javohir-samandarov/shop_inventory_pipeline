from .ingest import load_data
from .transform import transform_catalog, transform_product
from .load import save_to_db
from loguru import logger

def run_pipeline(catalog_path: str, product_path: str):
    logger.info("🚀 Starting data pipeline")
    
    # Collect raw data
    raw_catalogs = load_data(catalog_path)
    raw_products = load_data(product_path)
    
    # Clean and organize
    clean_catalogs = transform_catalog(raw_catalogs)
    clean_products = transform_product(raw_products)
    
    # Store safely
    save_to_db(clean_catalogs, clean_products)
    logger.success("Pipeline completed!")