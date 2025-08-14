from sqlalchemy import create_engine, Column, Integer, String, Float, DateTime, ForeignKey
from sqlalchemy.orm import declarative_base, relationship

Base = declarative_base()

class Catalog(Base):
    __tablename__ = "catalogs"
    catalog_id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    created_at = Column(DateTime(timezone=True))
    products = relationship("Product", backref="catalog")

class Product(Base):
    __tablename__ = "products"
    product_id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    price = Column(Float, nullable=False)
    catalog_id = Column(Integer, ForeignKey("catalogs.catalog_id"))
    updated_at = Column(DateTime(timezone=True))