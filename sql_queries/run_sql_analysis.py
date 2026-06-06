import sqlite3
import pandas as pd
import os

def run_sql_analysis(db_path=':memory:', data_path='../data/cleaned_pizza_sales.csv', sql_path='queries.sql'):
    # Adjust paths if run from root directory
    if not os.path.exists(data_path):
        data_path = 'data/cleaned_pizza_sales.csv'
    if not os.path.exists(sql_path):
        sql_path = 'sql_queries/queries.sql'
        
    if not os.path.exists(data_path):
        print("Cleaned data not found. Please run data_preprocessing.py first.")
        return

    # Load data
    df = pd.read_csv(data_path)
    
    # Create SQLite connection
    conn = sqlite3.connect(db_path)
    
    # Write DataFrame to SQLite table
    df.to_sql('pizza_sales', conn, if_exists='replace', index=False)
    
    # Read SQL file
    with open(sql_path, 'r') as file:
        sql_script = file.read()
        
    # Split queries by semicolon to execute individually
    queries = sql_script.split(';')
    
    print("\n--- Running SQL Analysis ---\n")
    
    for query in queries:
        query = query.strip()
        if query:
            # Extract comment/title to print
            lines = query.split('\n')
            title = [line for line in lines if line.startswith('--')]
            if title:
                print(f"Executing: {title[0]}")
            else:
                print("Executing Query...")
                
            try:
                result_df = pd.read_sql_query(query, conn)
                print(result_df)
                print("-" * 50)
            except Exception as e:
                print(f"Error executing query: {e}")
                
    conn.close()
    print("SQL Analysis Complete.")

if __name__ == '__main__':
    run_sql_analysis()
