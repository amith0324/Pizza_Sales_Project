import pandas as pd
import numpy as np

def clean_and_preprocess(input_path='data/pizza_sales.csv', output_path='data/cleaned_pizza_sales.csv'):
    print("Starting Data Cleaning and Preprocessing...")
    
    try:
        df = pd.read_csv(input_path)
    except FileNotFoundError:
        print(f"File not found: {input_path}")
        return None

    # 1. Handling Missing Values
    print(f"Missing values before cleaning:\n{df.isnull().sum()}")
    
    # For categorical like 'pizza_size', we can fill with mode
    mode_size = df['pizza_size'].mode()[0]
    df['pizza_size'] = df['pizza_size'].fillna(mode_size)
    
    # For numerical like 'quantity', fill with 1 (assuming at least 1 pizza was ordered)
    df['quantity'] = df['quantity'].fillna(1)
    
    # Re-calculate total price in case quantity was missing but unit_price was present
    df['total_price'] = df['quantity'] * df['unit_price']
    
    # 2. Removing Duplicates
    initial_shape = df.shape
    df.drop_duplicates(inplace=True)
    print(f"Removed {initial_shape[0] - df.shape[0]} duplicate rows.")
    
    # 3. Correct Date and Time Formatting
    # Ensure order_date is datetime
    df['order_date'] = pd.to_datetime(df['order_date'])
    
    # Ensure order_time is a standard string or datetime format
    # Easiest way is to keep it as string HH:MM:SS or convert to a proper time object
    df['order_time'] = pd.to_datetime(df['order_time'], format='%H:%M:%S').dt.time
    
    # 4. Feature Engineering
    # Extract day name
    df['day_name'] = df['order_date'].dt.day_name()
    
    # Month name
    df['month_name'] = df['order_date'].dt.month_name()
    
    # Hour
    # convert time back to string to easily extract hour if we want, or just get from datetime object
    # Since order_time is datetime.time, we can extract hour directly
    df['hour'] = df['order_time'].apply(lambda x: x.hour)
    
    # Weekday vs Weekend
    df['is_weekend'] = df['day_name'].isin(['Saturday', 'Sunday']).map({True: 'Weekend', False: 'Weekday'})
    
    # 5. Data Validation and Consistency Checks
    # Check for negative prices or quantities
    df.loc[df['quantity'] <= 0, 'quantity'] = 1
    df.loc[df['unit_price'] <= 0, 'unit_price'] = df['unit_price'].median()
    df['total_price'] = df['quantity'] * df['unit_price']
    
    # Save the cleaned dataset
    df.to_csv(output_path, index=False)
    print(f"Data Cleaning and Preprocessing Complete! Cleaned dataset saved to {output_path}")
    print(df.head())
    return df

if __name__ == '__main__':
    clean_and_preprocess()
