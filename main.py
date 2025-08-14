import typer  
from sqlalchemy import create_engine, select, func  
from sqlalchemy.orm import Session  
from etl.models import Catalog, Product  
import os

# Use environment variable for DB path
DB_PATH = os.getenv('DB_PATH', 'inventory.db')
engine = create_engine(f"sqlite:///{DB_PATH}")

# Create our command machine  
app = typer.Typer()  
#engine = create_engine("sqlite:///inventory.db")  

@app.command()  
def load_data():  
    """Start the data cleaning factory"""  
    from etl.pipeline import run_pipeline  
    run_pipeline("data/catalogs.csv", "data/products.json")  
    print("All clean! Data ready to use!")  

@app.command()  
def show_products(category_id: int):  
    """Show products in a category"""  
    with Session(engine) as session:  
        products = session.scalars(  
            select(Product).where(Product.catalog_id == category_id)  
        ).all()  
        
        if not products:  
            print(f"No products found in category {category_id}")  
            return  
            
        print(f"Products in category #{category_id}:")  
        for p in products:  
            print(f"  • {p.name} (${p.price})")  

@app.command()
def top_products(
    number: int = typer.Option(5, "--number", "-n", help="Number of products to show")
):
    """Show top expensive products"""
    with Session(engine) as session:
        products = session.scalars(
            select(Product).order_by(Product.price.desc()).limit(number)
        ).all()
        
        print(f"Top {number} most expensive products:")
        for i, p in enumerate(products, 1):
            print(f"  {i}. {p.name} - ${p.price}")

@app.command()  
def category_stats():  
    """Count products per category"""  
    with Session(engine) as session:  
        counts = session.execute(  
            select(Catalog.name, func.count(Product.product_id))  
            .join(Product)  
            .group_by(Catalog.name)  
        ).all()  
        
        print("Products per category:")  
        for name, count in counts:  
            print(f"  {name}: {count} products")  

if __name__ == "__main__":
    print(f"Using database at: {DB_PATH}")  
    app()  