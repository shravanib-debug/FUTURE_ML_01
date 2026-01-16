import pandas as pd
import numpy as np
import os

def load_data(filepath):
    """
    Load data from a CSV file.
    """
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"File not found: {filepath}")
    
    # Try different encodings as Superstore often has encoding issues
    try:
        df = pd.read_csv(filepath, encoding='utf-8')
    except UnicodeDecodeError:
        df = pd.read_csv(filepath, encoding='windows-1252')
        
    return df

def clean_data(df):
    """
    Perform initial data cleaning on the dataframe.
    """
    # Standardize column names
    df.columns = df.columns.str.lower().str.replace(' ', '_').str.replace('-', '_')
    
    # Convert dates
    # Superstore usually has 'order_date' and 'ship_date'
    date_cols = ['order_date', 'ship_date']
    for col in date_cols:
        if col in df.columns:
            df[col] = pd.to_datetime(df[col], errors='coerce')
            
    # Remove duplicates
    initial_len = len(df)
    df = df.drop_duplicates()
    if len(df) < initial_len:
        print(f"Removed {initial_len - len(df)} duplicate rows.")
        
    # Handle missing values (basic strategy)
    # For numeric, maybe fill 0? For cat, fill 'Unknown'?
    # It depends on the column. For Superstore, usually safe to drop small missing or fill specific.
    # We will just report them for now or fill typical ones.
    
    return df

if __name__ == "__main__":
    # Test execution
    data_path = os.path.join("..", "data", "superstore_sales.csv")
    if os.path.exists(data_path):
        df = load_data(data_path)
        df_clean = clean_data(df)
        print("Data loaded and cleaned.")
        print(df_clean.info())
    else:
        print("Data file not found for testing.")
