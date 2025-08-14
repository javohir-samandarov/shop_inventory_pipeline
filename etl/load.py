from sqlalchemy import create_engine
from .models import Base
from loguru import logger
import os

def save_to_db(catalog_df, product_df):
    db_path = os.getenv('DB_PATH', 'inventory.db')
    engine = create_engine(f"sqlite:///{db_path}")

#def save_to_db(catalog_df, product_df, db_url="sqlite:///inventory.db"):
#    engine = create_engine(db_url)
    Base.metadata.create_all(engine)
    
    with engine.begin() as conn:
        catalog_df.to_sql("catalogs", conn, if_exists="replace", index=False)
        product_df.to_sql("products", conn, if_exists="replace", index=False)
    
    logger.success(f"Data stored in database at: {db_path}")