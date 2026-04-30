import pandas as pd
import numpy as np
import pathlib
import re
import argparse
import sys

# Define base paths dynamically
BASE_DIR = pathlib.Path(__file__).parent
RAW_DIR = BASE_DIR / 'data' / 'raw'
PROCESSED_DIR = BASE_DIR / 'data' / 'processed'

def load_csv(filepath):
    """Loads a CSV file with error handling."""
    try:
        return pd.read_csv(filepath)
    except FileNotFoundError:
        print(f"Error: File not found at {filepath}")
        sys.exit(1)
    except pd.errors.EmptyDataError:
        print(f"Error: File is empty at {filepath}")
        sys.exit(1)

def is_valid_email(email):
    """Regex check for valid email."""
    if pd.isna(email):
        return False
    # Basic validation: contains something, an '@', something, a '.', and something
    return bool(re.match(r'^[^@]+@[^@]+\.[^@]+$', str(email)))

def parse_order_date(val):
    """Custom multi-format date parser."""
    if pd.isna(val):
        return pd.NaT
    for fmt in ('%Y-%m-%d', '%d/%m/%Y', '%m-%d-%Y'):
        try:
            return pd.to_datetime(val, format=fmt)
        except ValueError:
            pass
    return pd.NaT

def clean_customers(df):
    """Applies cleaning rules to the customers dataframe."""
    initial_rows = len(df)
    
    # Parse signup_date first to sort correctly
    df['signup_date'] = pd.to_datetime(df['signup_date'], format='%Y-%m-%d', errors='coerce')
    missing_dates = df['signup_date'].isna().sum()
    if missing_dates > 0:
        print(f"Warning: {missing_dates} unparseable signup_date values found.")

    # Remove duplicates, keeping the most recent signup_date
    df = df.sort_values('signup_date').drop_duplicates(subset=['customer_id'], keep='last')
    deduped_rows = len(df)

    # Standardize emails and flag invalid ones
    df['email'] = df['email'].str.lower()
    df['is_valid_email'] = df['email'].apply(is_valid_email)

    # Strip whitespace
    df['name'] = df['name'].str.strip()
    df['region'] = df['region'].str.strip()

    # Fill missing region
    df['region'] = df['region'].fillna('Unknown')
    
    print(f"Customers Report: Started with {initial_rows} rows. Removed {initial_rows - deduped_rows} duplicates.")
    return df

def clean_orders(df):
    """Applies cleaning rules to the orders dataframe."""
    initial_rows = len(df)

    # Drop unrecoverable rows
    df = df.dropna(subset=['customer_id', 'order_id'], how='all')
    dropped_rows = initial_rows - len(df)

    # Parse order_date
    df['order_date'] = df['order_date'].apply(parse_order_date)

    # Fill missing amount with median per product
    df['amount'] = df['amount'].fillna(df.groupby('product')['amount'].transform('median'))

    # Normalize status
    status_map = {'done': 'completed', 'canceled': 'cancelled'}
    df['status'] = df['status'].str.lower().str.strip()
    df['status'] = df['status'].replace(status_map)
    valid_statuses = {'completed', 'pending', 'cancelled', 'refunded'}
    df.loc[~df['status'].isin(valid_statuses), 'status'] = 'pending' # Fallback for unknown

    # Add derived column
    df['order_year_month'] = df['order_date'].dt.to_period('M').astype(str)

    print(f"Orders Report: Started with {initial_rows} rows. Dropped {dropped_rows} unrecoverable rows.")
    return df

def main():
    parser = argparse.ArgumentParser(description="Clean raw CSV datasets.")
    parser.parse_args() # For potential future CLI args

    print("--- Starting Data Cleaning ---")
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

    # Load data
    customers_raw = load_csv(RAW_DIR / 'customers.csv')
    orders_raw = load_csv(RAW_DIR / 'orders.csv')

    # Print Nulls Before
    print("\nNull counts BEFORE cleaning (Customers):\n", customers_raw.isna().sum())
    
    # Clean data
    customers_clean = clean_customers(customers_raw)
    orders_clean = clean_orders(orders_raw)

    # Print Nulls After
    print("\nNull counts AFTER cleaning (Customers):\n", customers_clean.isna().sum())

    # Save data
    customers_clean.to_csv(PROCESSED_DIR / 'customers_clean.csv', index=False)
    orders_clean.to_csv(PROCESSED_DIR / 'orders_clean.csv', index=False)
    print("\nCleaned datasets saved to 'data/processed/'.")

if __name__ == "__main__":
    main()