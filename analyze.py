import pandas as pd
import pathlib
import argparse
import sys

BASE_DIR = pathlib.Path(__file__).parent
PROCESSED_DIR = BASE_DIR / 'data' / 'processed'
RAW_DIR = BASE_DIR / 'data' / 'raw'

def load_csv(filepath):
    try:
        return pd.read_csv(filepath)
    except FileNotFoundError:
        print(f"Error: {filepath} not found. Please run clean_data.py first.")
        sys.exit(1)

def perform_merges(orders, customers, products):
    """Merges datasets explicitly and reports orphaned records."""
    
    # 1. Join Orders and Customers
    orders_with_customers = pd.merge(
        orders, 
        customers, 
        on='customer_id', 
        how='left'
    )
    
    missing_customers = orders_with_customers['name'].isna().sum()
    print(f"Merge Report: {missing_customers} order rows have no matching customer.")

    # 2. Join with Products
    full_data = pd.merge(
        orders_with_customers,
        products,
        left_on='product',
        right_on='product_name',
        how='left'
    )

    missing_products = full_data['product_name'].isna().sum()
    print(f"Merge Report: {missing_products} order rows have no matching product.")
    
    return full_data

def generate_insights(df):
    """Derives required business metrics and saves to CSV."""
    
    # Convert date back to datetime for accurate operations
    df['order_date'] = pd.to_datetime(df['order_date'])
    completed_orders = df[df['status'] == 'completed'].copy()

    # 1. Monthly Revenue Trend
    monthly_rev = completed_orders.groupby('order_year_month')['amount'].sum().reset_index()
    monthly_rev.rename(columns={'amount': 'total_revenue'}, inplace=True)
    monthly_rev.to_csv(PROCESSED_DIR / 'monthly_revenue.csv', index=False)

    # 2. Top Customers & Churn Indicator
    max_date = df['order_date'].max()
    
    # Total spend per customer (completed only)
    customer_spend = completed_orders.groupby(['customer_id', 'name', 'region'])['amount'].sum().reset_index()
    customer_spend.rename(columns={'amount': 'total_spend'}, inplace=True)
    
    # Calculate last order date to determine churn
    last_orders = completed_orders.groupby('customer_id')['order_date'].max().reset_index()
    last_orders['days_since_last_order'] = (max_date - last_orders['order_date']).dt.days
    last_orders['churned'] = last_orders['days_since_last_order'] > 90
    
    # Merge churn flag back to top customers
    top_customers = pd.merge(customer_spend, last_orders[['customer_id', 'churned']], on='customer_id', how='left')
    top_customers = top_customers.sort_values('total_spend', ascending=False).head(10)
    top_customers['churned'] = top_customers['churned'].fillna(True) # If no completed orders, consider churned
    top_customers.to_csv(PROCESSED_DIR / 'top_customers.csv', index=False)

    # 3. Category Performance
    # Use full df to count all orders, but revenue only from completed? 
    # Assumption: Revenue and AOV based on completed orders. Num orders = all orders.
    cat_revenue = completed_orders.groupby('category')['amount'].agg(['sum', 'mean']).reset_index()
    cat_revenue.rename(columns={'sum': 'total_revenue', 'mean': 'average_order_value'}, inplace=True)
    
    cat_counts = df.groupby('category').size().reset_index(name='number_of_orders')
    
    category_perf = pd.merge(cat_revenue, cat_counts, on='category', how='outer')
    category_perf.to_csv(PROCESSED_DIR / 'category_performance.csv', index=False)

    # 4. Regional Analysis
    # Num customers: unique customers per region
    reg_customers = df.groupby('region')['customer_id'].nunique().reset_index(name='number_of_customers')
    reg_orders = df.groupby('region').size().reset_index(name='number_of_orders')
    reg_revenue = completed_orders.groupby('region')['amount'].sum().reset_index(name='total_revenue')
    
    regional = pd.merge(reg_customers, reg_orders, on='region', how='outer')
    regional = pd.merge(regional, reg_revenue, on='region', how='outer').fillna(0)
    regional['avg_revenue_per_customer'] = regional['total_revenue'] / regional['number_of_customers']
    regional['avg_revenue_per_customer'] = regional['avg_revenue_per_customer'].fillna(0)
    
    regional.to_csv(PROCESSED_DIR / 'regional_analysis.csv', index=False)
    print("Analysis complete. Files saved to data/processed/")

def main():
    parser = argparse.ArgumentParser(description="Merge and Analyze Data.")
    parser.parse_args()

    print("--- Starting Data Analysis ---")
    orders_clean = load_csv(PROCESSED_DIR / 'orders_clean.csv')
    customers_clean = load_csv(PROCESSED_DIR / 'customers_clean.csv')
    products = load_csv(RAW_DIR / 'products.csv')

    full_data = perform_merges(orders_clean, customers_clean, products)
    generate_insights(full_data)

if __name__ == "__main__":
    main()