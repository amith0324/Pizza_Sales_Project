import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta
import os

def generate_pizza_data(num_records=5000):
    # Setup data choices
    categories = ['Classic', 'Supreme', 'Veggie', 'Chicken']
    
    pizzas = {
        'Classic': ['Margherita', 'Pepperoni', 'Hawaiian', 'Cheese'],
        'Supreme': ['Spicy Italian', 'Meat Lovers', 'Extravaganzza'],
        'Veggie': ['Mushroom', 'Veggie Supreme', 'Spinach & Feta'],
        'Chicken': ['BBQ Chicken', 'Buffalo Chicken', 'Chicken Tikka']
    }
    
    sizes = ['S', 'M', 'L', 'XL']
    
    # Base prices
    base_prices = {
        'Classic': {'S': 10, 'M': 14, 'L': 18, 'XL': 22},
        'Supreme': {'S': 12, 'M': 16, 'L': 20, 'XL': 25},
        'Veggie': {'S': 11, 'M': 15, 'L': 19, 'XL': 23},
        'Chicken': {'S': 13, 'M': 17, 'L': 21, 'XL': 26}
    }
    
    start_date = datetime(2023, 1, 1)
    end_date = datetime(2023, 12, 31)
    date_range = (end_date - start_date).days
    
    data = []
    
    for i in range(1, num_records + 1):
        order_id = i
        category = random.choice(categories)
        pizza_name = random.choice(pizzas[category])
        size = random.choices(sizes, weights=[20, 40, 30, 10])[0]
        quantity = random.choices([1, 2, 3, 4, 5], weights=[60, 25, 10, 3, 2])[0]
        
        # Random date and time
        random_days = random.randint(0, date_range)
        order_dt = start_date + timedelta(days=random_days)
        # Random hour mostly between 11 AM and 11 PM
        hour = int(np.random.normal(18, 3)) 
        hour = max(11, min(23, hour))
        minute = random.randint(0, 59)
        second = random.randint(0, 59)
        
        order_date_str = order_dt.strftime('%Y-%m-%d')
        order_time_str = f"{hour:02d}:{minute:02d}:{second:02d}"
        
        unit_price = base_prices[category][size] + round(random.uniform(-0.5, 1.5), 2)
        total_price = unit_price * quantity
        
        # Introduce some missing/messy data occasionally for cleaning exercise
        if random.random() < 0.01:
            size = np.nan
        if random.random() < 0.005:
            quantity = np.nan
            
        data.append([
            order_id,
            pizza_name,
            category,
            size,
            quantity,
            order_date_str,
            order_time_str,
            round(total_price, 2),
            round(unit_price, 2)
        ])
        
    df = pd.DataFrame(data, columns=[
        'order_id', 'pizza_name', 'pizza_category', 'pizza_size', 
        'quantity', 'order_date', 'order_time', 'total_price', 'unit_price'
    ])
    
    # Introduce duplicates
    num_dupes = 50
    dupes = df.sample(num_dupes)
    df = pd.concat([df, dupes], ignore_index=True)
    
    # Save
    os.makedirs('data', exist_ok=True)
    df.to_csv('data/pizza_sales.csv', index=False)
    print(f"Generated data/pizza_sales.csv with {len(df)} rows.")

if __name__ == '__main__':
    generate_pizza_data(10000)
