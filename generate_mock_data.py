import pandas as pd
import numpy as np
import pathlib
import os
from datetime import datetime, timedelta
import random

def generate_data():
    base_dir = pathlib.Path(__file__).parent / 'data' / 'raw'
    os.makedirs(base_dir, exist_ok=True)
    
    # Set random seed for reproducibility
    np.random.seed(42)
    random.seed(42)
    
   
    
    #  names, cities, regions
    first_names = ['Aarav', 'Vihaan', 'Vivaan', 'Ananya', 'Diya', 'Advik', 'Kabir', 'Aadhya', 
                   'Sai', 'Pranav', 'Ishaan', 'Reyansh', 'Ayaan', 'Krishna', 'Shaurya', 'Tanvi',
                   'Sanya', 'Priya', 'Rohan', 'Sneha', 'Raj', 'Meera', 'Arjun', 'Neha', 'Vikram',
                   'Pooja', 'Manish', 'Divya', 'Rakesh', 'Swati', 'Ankit', 'Kavita', 'Sunil', 'Geeta']
    
    last_names = ['Sharma', 'Verma', 'Patel', 'Kumar', 'Singh', 'Reddy', 'Gupta', 'Nair',
                  'Joshi', 'Malhotra', 'Mehta', 'Choudhary', 'Rao', 'Das', 'Menon', 'Iyer']
    
    _cities = {
        'North': ['Delhi', 'Chandigarh', 'Lucknow', 'Jaipur', 'Amritsar', 'Noida', 'Gurugram'],
        'South': ['Bangalore', 'Chennai', 'Hyderabad', 'Coimbatore', 'Kochi', 'Mysore', 'Trivandrum'],
        'East': ['Kolkata', 'Bhubaneswar', 'Patna', 'Ranchi', 'Guwahati', 'Siliguri'],
        'West': ['Mumbai', 'Pune', 'Ahmedabad', 'Surat', 'Vadodara', 'Nashik', 'Goa'],
        'Central': ['Bhopal', 'Indore', 'Nagpur', 'Raipur', 'Jabalpur']
    }
    
    # Email domains
    domains = ['gmail.com', 'yahoo.co.in', 'rediffmail.com', 'outlook.com', 'hotmail.com', 'protonmail.com']
    
    # Generate 120 customers (clean + intentionally dirty)
    n_customers = 120
    customers_data = []
    
    for i in range(n_customers):
        # Intentionally create duplicate IDs (every 20th customer duplicates the 5th one)
        if i > 0 and i % 20 == 0 and len(customers_data) > 5:
            customer_id = customers_data[5]['customer_id']  # Duplicate existing ID
        else:
            customer_id = 1000 + i
        
        # Names with occasional trailing spaces
        name = random.choice(first_names) + ' ' + random.choice(last_names)
        if i % 15 == 0:  # Every 15th name has whitespace issues
            name = ' ' + name + ' ' if i % 30 == 0 else ' ' + name
        
        # Email - intentionally malformed
        email = None
        if i % 10 == 0:  # Every 10th is missing
            email = None
        elif i % 7 == 0:  # Every 7th is malformed (missing @)
            email = name.lower().replace(' ', '') + random.choice(domains).replace('@', '')
        else:
            email = name.lower().replace(' ', '.') + '@' + random.choice(domains)
        
        # Region with occasional None values
        if i % 12 == 0:
            region = None
        else:
            region = random.choice(list(_cities.keys()))
            city = random.choice(_cities[region])
            if i % 8 == 0:  # Add city to region for richness
                region = f"{region} - {city}"
        
        # Signup date (some invalid)
        if i % 18 == 0:
            signup_date = 'invalid_date'
        elif i % 25 == 0:
            signup_date = '2023-15-45'  # Completely invalid
        else:
            date = datetime(2023, random.randint(1, 12), random.randint(1, 28))
            signup_date = date.strftime('%Y-%m-%d')
        
        customers_data.append({
            'customer_id': customer_id,
            'name': name,
            'email': email,
            'region': region,
            'signup_date': signup_date
        })
    
    # Add extra duplicate of customer 1005 at the end
    customers_data.append(customers_data[5].copy())
    
    customers = pd.DataFrame(customers_data)
    customers.to_csv(base_dir / 'customers.csv', index=False)
    print(f"✅ Generated {len(customers)} customer records")
    
    # ========================================================================
    # 2. PRODUCTS TABLE ( product catalog - 30+ products)
    # ========================================================================
    
    products_data = [
        # Electronics
        {'product_id': 1001, 'product_name': 'iPhone 14', 'category': 'Electronics', 'unit_price': 79900.0},
        {'product_id': 1002, 'product_name': 'Samsung Galaxy S23', 'category': 'Electronics', 'unit_price': 74999.0},
        {'product_id': 1003, 'product_name': 'OnePlus 11R', 'category': 'Electronics', 'unit_price': 39999.0},
        {'product_id': 1004, 'product_name': 'MacBook Air M2', 'category': 'Electronics', 'unit_price': 119900.0},
        {'product_id': 1005, 'product_name': 'Dell XPS 15', 'category': 'Electronics', 'unit_price': 165000.0},
        {'product_id': 1006, 'product_name': 'Sony WH-1000XM5', 'category': 'Electronics', 'unit_price': 29990.0},
        {'product_id': 1007, 'product_name': 'iPad Air', 'category': 'Electronics', 'unit_price': 59900.0},
        
        # Traditional  items
        {'product_id': 2001, 'product_name': 'Cotton Saree', 'category': 'Traditional', 'unit_price': 2500.0},
        {'product_id': 2002, 'product_name': 'Silk Kurta', 'category': 'Traditional', 'unit_price': 3500.0},
        {'product_id': 2003, 'product_name': 'Leather Juttis', 'category': 'Footwear', 'unit_price': 1200.0},
        {'product_id': 2004, 'product_name': 'Brass Pooja Thali', 'category': 'Home Decor', 'unit_price': 450.0},
        {'product_id': 2005, 'product_name': 'Wooden Dhol', 'category': 'Musical', 'unit_price': 3200.0},
        
        # Grocery/Food
        {'product_id': 3001, 'product_name': 'Basmati Rice 5kg', 'category': 'Grocery', 'unit_price': 450.0},
        {'product_id': 3002, 'product_name': 'Aashirvaad Atta 10kg', 'category': 'Grocery', 'unit_price': 380.0},
        {'product_id': 3003, 'product_name': 'Fortune Oil 1L', 'category': 'Grocery', 'unit_price': 115.0},
        {'product_id': 3004, 'product_name': 'Amul Gold Milk 1L', 'category': 'Dairy', 'unit_price': 64.0},
        {'product_id': 3005, 'product_name': 'MTR Sambhar Mix', 'category': 'Ready Food', 'unit_price': 85.0},
        
        # Accessories
        {'product_id': 4001, 'product_name': 'Fastrack Watch', 'category': 'Accessories', 'unit_price': 2995.0},
        {'product_id': 4002, 'product_name': 'Noise Smart Band', 'category': 'Accessories', 'unit_price': 1999.0},
        {'product_id': 4003, 'product_name': 'Boat Bassheads 225', 'category': 'Accessories', 'unit_price': 1099.0},
        {'product_id': 4004, 'product_name': 'Mivi Sunglasses', 'category': 'Fashion', 'unit_price': 899.0},
        
        # Furniture
        {'product_id': 5001, 'product_name': 'Wooden Study Table', 'category': 'Furniture', 'unit_price': 8500.0},
        {'product_id': 5002, 'product_name': 'Office Chair', 'category': 'Furniture', 'unit_price': 4500.0},
        {'product_id': 5003, 'product_name': 'Bookshelf', 'category': 'Furniture', 'unit_price': 7200.0},
        {'product_id': 5004, 'product_name': 'Bean Bag', 'category': 'Furniture', 'unit_price': 2200.0},
    ]
    
    # Add some intentionally bad product entries
    products_data.append({'product_id': 9999, 'product_name': None, 'category': 'Invalid', 'unit_price': None})
    products_data.append({'product_id': 9998, 'product_name': '   ', 'category': '   ', 'unit_price': -100})
    
    products = pd.DataFrame(products_data)
    products.to_csv(base_dir / 'products.csv', index=False)
    print(f"✅ Generated {len(products)} product records")
    
    # ========================================================================
    # 3. ORDERS TABLE (150+ orders with  data)
    # ========================================================================
    
    order_statuses = ['completed', 'pending', 'canceled', 'refunded', 'DONE', 'PROCESSING', 'shipped', 'delivered']
    _cities_list = ['Mumbai', 'Delhi', 'Bangalore', 'Hyderabad', 'Chennai', 'Kolkata', 'Pune', 'Jaipur', 
                          'Ahmedabad', 'Lucknow', 'Nagpur', 'Indore', 'Patna', 'Bhopal', 'Vadodara', 'Surat']
    
    n_orders = 160
    orders_data = []
    
    for i in range(n_orders):
        # Order ID (some nulls)
        if i % 17 == 0:
            order_id = None
        else:
            order_id = 10000 + i
        
        # Customer ID (some random invalid)
        if i % 13 == 0:
            customer_id = 99999  # Non-existent customer
        elif i % 19 == 0:
            customer_id = None
        else:
            customer_id = random.choice(customers_data[:100])['customer_id']  # Most exist
        
        # Product (some not in products table to test joins)
        if i % 11 == 0:
            product = 'Non-existent Product'
        else:
            product = random.choice(products_data[:-2])['product_name']  # Skip bad products
        
        # Amount (missing values, negative, zero)
        if i % 9 == 0:
            amount = None
        elif i % 14 == 0:
            amount = -random.uniform(100, 5000)  # Negative amount
        elif i % 20 == 0:
            amount = 0
        else:
            amount = round(random.uniform(100, 50000), 2)
        
        # Order date with mixed formats ( context)
        order_date = None
        if i % 5 == 0:
            if i % 3 == 0:
                order_date = datetime(2024, random.randint(1, 12), random.randint(1, 28)).strftime('%d/%m/%Y')  # DD/MM/YYYY
            else:
                order_date = datetime(2024, random.randint(1, 12), random.randint(1, 28)).strftime('%m-%d-%Y')  # MM-DD-YYYY
        elif i % 8 == 0:
            order_date = '2024-15-35'  # Completely invalid
        else:
            order_date = datetime(2024, random.randint(1, 12), random.randint(1, 28)).strftime('%Y-%m-%d')
        
        # Status (messy)
        if i % 7 == 0:
            status = random.choice(['DONE', 'FINISHED', 'CMPLT', 'DONE FINISHED'])
        elif i % 12 == 0:
            status = None
        else:
            status = random.choice(order_statuses)
        
        # Add  city for delivery location
        if i % 10 == 0:
            delivery_city = None
        else:
            delivery_city = random.choice(_cities_list)
        
        orders_data.append({
            'order_id': order_id,
            'customer_id': customer_id,
            'product': product,
            'amount': amount,
            'order_date': order_date,
            'status': status,
            'delivery_city': delivery_city
        })
    
    # Completely null row
    orders_data.append({'order_id': None, 'customer_id': None, 'product': None, 
                        'amount': None, 'order_date': None, 'status': None, 'delivery_city': None})
    
    orders = pd.DataFrame(orders_data)
    orders.to_csv(base_dir / 'orders.csv', index=False)
    print(f"✅ Generated {len(orders)} order records")
    
    # ========================================================================
    # Summary
    # ========================================================================
    print("\n" + "="*50)
    print(f"✅ Mock  E-commerce Data Generated Successfully!")
    print(f"📂 Location: {base_dir}")
    print("="*50)
    print(f"\n📊 Data Statistics:")
    print(f"   • Customers: {len(customers)} rows")
    print(f"   • Products:  {len(products)} rows")
    print(f"   • Orders:    {len(orders)} rows")
    print("\n🐛 Intentionally Injected Errors:")
    print("   • Duplicate customer IDs ✓")
    print("   • Missing/Null values in all tables ✓")
    print("   • Malformed emails (missing @) ✓")
    print("   • Invalid dates (mixed formats) ✓")
    print("   • Negative/zero amounts ✓")
    print("   • Non-existent product references ✓")
    print("   • Messy status strings ✓")
    print("   • Products not appearing in orders (for join testing) ✓")

if __name__ == "__main__":
    generate_data()