# Pizza Sales Analysis Dashboard Project 🍕

## Overview
This is a complete end-to-end Data Analysis and Business Intelligence project that analyzes pizza sales performance using Python, Pandas, SQL, and Streamlit. The project includes data generation, data cleaning, exploratory data analysis, SQL KPI calculation, and a fully interactive Streamlit dashboard.

## Folder Structure
```
Pizza_Sales_Project/
│
├── data/
│   ├── generate_data.py          # Script to generate realistic mock pizza sales data
│   ├── pizza_sales.csv           # Raw dataset
│   └── cleaned_pizza_sales.csv   # Cleaned dataset ready for analysis
├── notebooks/
│   └── data_preprocessing.py     # Script to clean data and engineer features
├── sql_queries/
│   ├── queries.sql               # SQL queries for all KPI calculations
│   └── run_sql_analysis.py       # Python script to run SQL queries via SQLite
├── dashboard/                    # (For PowerBI / Tableau files if applicable)
├── streamlit_app/
│   └── app.py                    # Main Streamlit dashboard application
├── screenshots/                  # (Placeholder for dashboard screenshots)
├── README.md                     # Project documentation
├── requirements.txt              # Dependencies
├── business_insights.md          # Generated insights and Q&A
└── presentation_content.md       # Slide deck content
```

## Features
- **Data Cleaning**: Handled missing values, removed duplicates, and corrected date/time formats.
- **Feature Engineering**: Extracted day name, month name, order hour, and weekend flags.
- **SQL Analysis**: Calculated core business KPIs (Total Revenue, Avg Order Value, Total Pizzas Sold) using SQL.
- **Interactive Dashboard**: A highly professional Streamlit UI with sidebar filters, KPI cards, daily/monthly trend charts, category breakdowns, and performance analysis charts (top 5 / bottom 5).

## Getting Started

### Prerequisites
Make sure you have Python installed.

### Installation
1. Navigate to the project directory:
   ```bash
   cd Pizza_Sales_Project
   ```
2. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

### Execution Steps
Run the project in the following order:

1. **Generate Data:** (If you don't have the dataset)
   ```bash
   python data/generate_data.py
   ```
2. **Clean Data:**
   ```bash
   python notebooks/data_preprocessing.py
   ```
3. **Run SQL Analysis (Optional):**
   ```bash
   python sql_queries/run_sql_analysis.py
   ```
4. **Launch Streamlit Dashboard:**
   ```bash
   streamlit run streamlit_app/app.py
   ```

## Tech Stack
- **Python**: Pandas, NumPy
- **Visualizations**: Plotly, Streamlit
- **Database**: SQLite (via Python sqlite3)
