# Shop Inventory Data Pipeline

ETL pipeline for processing shop inventory data with CLI interface and Docker support. This application ingests, transforms, and serves product catalog data through an easy-to-use command-line interface.

### Features

  ETL Pipeline: Extract, Transform, Load workflow for inventory data
  Multi-format Support: Process CSV and JSON input files
  Data Validation: Automatic cleaning of malformed entries
  CLI Interface: Simple commands for data querying
  Docker Support: Containerized for easy deployment
  SQLite Database: Persistent storage of processed data
  Unit Tests: Data validation and transformation tests

### Project Structure
<img width="234" height="453" alt="image" src="https://github.com/user-attachments/assets/f2091d01-1917-4b50-a427-788ac91fed3b" />

### Docker Installation

docker compose build  
mkdir data db

Run ETL Pipeline

docker compose run --rm inventory-app python main.py load-data

-Query products in category 1

docker compose run --rm inventory-app python main.py show-products 1

-Show top 5 expensive products

docker compose run --rm inventory-app python main.py top-products

-Get category statistics

docker compose run --rm inventory-app python main.py category-stats




