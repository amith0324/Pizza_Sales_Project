import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import os

# Set page config
st.set_page_config(
    page_title="Pizza Sales Dashboard",
    page_icon="🍕",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for UI
st.markdown("""
<style>
    .reportview-container {
        background: #f0f2f6;
    }
    .sidebar .sidebar-content {
        background: #ffffff;
    }
    .metric-card {
        background-color: #ffffff;
        padding: 20px;
        border-radius: 10px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        text-align: center;
        margin-bottom: 20px;
    }
    .metric-value {
        font-size: 28px;
        font-weight: bold;
        color: #1f77b4;
    }
    .metric-label {
        font-size: 14px;
        color: #555555;
    }
    h1, h2, h3 {
        color: #2c3e50;
    }
</style>
""", unsafe_allow_html=True)

# Load data
@st.cache_data
def load_data():
    data_path = 'data/cleaned_pizza_sales.csv'
    if not os.path.exists(data_path):
        data_path = '../data/cleaned_pizza_sales.csv'
        
    try:
        df = pd.read_csv(data_path)
        df['order_date'] = pd.to_datetime(df['order_date'])
        return df
    except FileNotFoundError:
        st.error("Cleaned data file not found. Please run data_preprocessing.py first.")
        return None

df = load_data()

if df is not None:
    # Sidebar Filters
    st.sidebar.header("🍕 Filter Dashboard")
    
    # Date Range Filter
    min_date = df['order_date'].min().date()
    max_date = df['order_date'].min().date() if pd.isna(df['order_date'].max()) else df['order_date'].max().date()
    
    start_date, end_date = st.sidebar.date_input(
        "Select Date Range",
        [min_date, max_date],
        min_value=min_date,
        max_value=max_date
    )
    
    # Category Filter
    categories = st.sidebar.multiselect(
        "Select Pizza Category",
        options=df['pizza_category'].unique(),
        default=df['pizza_category'].unique()
    )
    
    # Size Filter
    sizes = st.sidebar.multiselect(
        "Select Pizza Size",
        options=df['pizza_size'].unique(),
        default=df['pizza_size'].unique()
    )
    
    # Month Filter
    months = st.sidebar.multiselect(
        "Select Month",
        options=df['month_name'].unique(),
        default=df['month_name'].unique()
    )

    # Apply Filters
    mask = (
        (df['order_date'].dt.date >= start_date) & 
        (df['order_date'].dt.date <= end_date) &
        (df['pizza_category'].isin(categories)) &
        (df['pizza_size'].isin(sizes)) &
        (df['month_name'].isin(months))
    )
    filtered_df = df[mask]

    if filtered_df.empty:
        st.warning("No data available for the selected filters.")
    else:
        # Title
        st.title("🍕 Pizza Sales Analysis Dashboard")
        st.markdown("---")

        # KPI Metrics
        col1, col2, col3, col4, col5 = st.columns(5)
        
        total_revenue = filtered_df['total_price'].sum()
        total_orders = filtered_df['order_id'].nunique()
        avg_order_value = total_revenue / total_orders if total_orders > 0 else 0
        total_pizzas_sold = filtered_df['quantity'].sum()
        avg_pizzas_per_order = total_pizzas_sold / total_orders if total_orders > 0 else 0
        
        def display_metric(col, label, value, prefix=""):
            col.markdown(f"""
            <div class="metric-card">
                <div class="metric-label">{label}</div>
                <div class="metric-value">{prefix}{value}</div>
            </div>
            """, unsafe_allow_html=True)
            
        display_metric(col1, "Total Revenue", f"{total_revenue:,.2f}", "$")
        display_metric(col2, "Total Orders", f"{total_orders:,}")
        display_metric(col3, "Avg Order Value", f"{avg_order_value:,.2f}", "$")
        display_metric(col4, "Total Pizzas Sold", f"{total_pizzas_sold:,}")
        display_metric(col5, "Avg Pizzas Per Order", f"{avg_pizzas_per_order:,.2f}")

        # Charts row 1
        st.markdown("### 📈 Sales Trends")
        c1, c2 = st.columns(2)
        
        # Daily Trend
        daily_trend = filtered_df.groupby('day_name')['order_id'].nunique().reset_index()
        # Order days correctly
        days_order = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
        daily_trend['day_name'] = pd.Categorical(daily_trend['day_name'], categories=days_order, ordered=True)
        daily_trend = daily_trend.sort_values('day_name')
        
        fig_daily = px.bar(daily_trend, x='day_name', y='order_id', 
                           title='Daily Trend for Total Orders',
                           labels={'day_name': 'Day', 'order_id': 'Total Orders'},
                           color_discrete_sequence=['#1f77b4'])
        c1.plotly_chart(fig_daily, use_container_width=True)
        
        # Monthly Trend
        monthly_trend = filtered_df.groupby('month_name')['order_id'].nunique().reset_index()
        months_order = ['January', 'February', 'March', 'April', 'May', 'June', 
                        'July', 'August', 'September', 'October', 'November', 'December']
        monthly_trend['month_name'] = pd.Categorical(monthly_trend['month_name'], categories=months_order, ordered=True)
        monthly_trend = monthly_trend.sort_values('month_name')
        
        fig_monthly = px.line(monthly_trend, x='month_name', y='order_id', markers=True,
                              title='Monthly Trend for Total Orders',
                              labels={'month_name': 'Month', 'order_id': 'Total Orders'},
                              color_discrete_sequence=['#ff7f0e'])
        c2.plotly_chart(fig_monthly, use_container_width=True)

        # Charts row 2
        st.markdown("### 📊 Sales Distribution")
        c3, c4 = st.columns(2)
        
        # Category Sales Percentage
        cat_sales = filtered_df.groupby('pizza_category')['total_price'].sum().reset_index()
        fig_cat = px.pie(cat_sales, values='total_price', names='pizza_category', 
                         title='Percentage of Sales by Pizza Category',
                         hole=0.4, color_discrete_sequence=px.colors.qualitative.Pastel)
        fig_cat.update_traces(textposition='inside', textinfo='percent+label')
        c3.plotly_chart(fig_cat, use_container_width=True)
        
        # Size Sales Percentage
        size_sales = filtered_df.groupby('pizza_size')['total_price'].sum().reset_index()
        fig_size = px.pie(size_sales, values='total_price', names='pizza_size', 
                          title='Percentage of Sales by Pizza Size',
                          color_discrete_sequence=px.colors.qualitative.Set3)
        fig_size.update_traces(textposition='inside', textinfo='percent+label')
        c4.plotly_chart(fig_size, use_container_width=True)

        # Charts row 3
        st.markdown("### 🏆 Performance Analysis")
        
        # Funnel Chart
        funnel_data = filtered_df.groupby('pizza_category')['quantity'].sum().reset_index().sort_values(by='quantity', ascending=False)
        fig_funnel = px.funnel(funnel_data, x='quantity', y='pizza_category', 
                               title='Total Pizzas Sold by Pizza Category',
                               labels={'quantity': 'Total Sold', 'pizza_category': 'Category'})
        st.plotly_chart(fig_funnel, use_container_width=True)

        c5, c6 = st.columns(2)
        
        # Top 5 best sellers
        top_5 = filtered_df.groupby('pizza_name')['total_price'].sum().nlargest(5).reset_index()
        fig_top5 = px.bar(top_5, x='total_price', y='pizza_name', orientation='h',
                          title='Top 5 Best Sellers by Revenue',
                          labels={'total_price': 'Revenue ($)', 'pizza_name': 'Pizza Name'},
                          color='total_price', color_continuous_scale='Greens')
        fig_top5.update_layout(yaxis={'categoryorder':'total ascending'})
        c5.plotly_chart(fig_top5, use_container_width=True)
        
        # Bottom 5 worst sellers
        bottom_5 = filtered_df.groupby('pizza_name')['total_price'].sum().nsmallest(5).reset_index()
        fig_bottom5 = px.bar(bottom_5, x='total_price', y='pizza_name', orientation='h',
                             title='Bottom 5 Worst Sellers by Revenue',
                             labels={'total_price': 'Revenue ($)', 'pizza_name': 'Pizza Name'},
                             color='total_price', color_continuous_scale='Reds')
        fig_bottom5.update_layout(yaxis={'categoryorder':'total descending'})
        c6.plotly_chart(fig_bottom5, use_container_width=True)
        
        # Download data
        st.sidebar.markdown("---")
        st.sidebar.header("📥 Export Data")
        csv = filtered_df.to_csv(index=False).encode('utf-8')
        st.sidebar.download_button(
            label="Download Filtered Data as CSV",
            data=csv,
            file_name='filtered_pizza_sales.csv',
            mime='text/csv',
        )
