import pandas as pd
from etl.transform import transform_product

def test_missing_price():
    """Test if products without prices get removed"""
    test_data = pd.DataFrame({
        "product_id": [1, 2, 3],
        "name": ["Item A", "Item B", "Item C"],
        "price": [10.99, None, 15.50],  # Second item has no price
        "catalog_id": [1, 1, 2],
        "updated_at": ["2023-01-01", "2023-01-02", "2023-01-03"]
    })
    
    cleaned = transform_product(test_data)
    # Should only keep items 1 and 3
    assert len(cleaned) == 2
    assert 2 not in cleaned['product_id'].values

def test_name_cleaning():
    """Test if extra spaces are removed from names"""
    test_data = pd.DataFrame({
        "product_id": [1],
        "name": ["  Extra  Spaces  "],
        "price": [9.99],
        "catalog_id": [1],
        "updated_at": ["2023-01-01"]
    })
    
    cleaned = transform_product(test_data)
    assert cleaned.iloc[0]['name'] == "Extra Spaces"