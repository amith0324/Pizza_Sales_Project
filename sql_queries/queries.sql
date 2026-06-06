-- SQL Analysis Queries for Pizza Sales

-- 1. Total Revenue
SELECT ROUND(SUM(total_price), 2) AS Total_Revenue 
FROM pizza_sales;

-- 2. Average Order Value
SELECT ROUND(SUM(total_price) / COUNT(DISTINCT order_id), 2) AS Average_Order_Value 
FROM pizza_sales;

-- 3. Total Pizzas Sold
SELECT SUM(quantity) AS Total_Pizzas_Sold 
FROM pizza_sales;

-- 4. Total Orders
SELECT COUNT(DISTINCT order_id) AS Total_Orders 
FROM pizza_sales;

-- 5. Average Pizzas Per Order
SELECT ROUND(SUM(quantity) * 1.0 / COUNT(DISTINCT order_id), 2) AS Avg_Pizzas_Per_Order 
FROM pizza_sales;

-- 6. Daily Trend for Total Orders
SELECT day_name, COUNT(DISTINCT order_id) AS Total_Orders
FROM pizza_sales
GROUP BY day_name
ORDER BY Total_Orders DESC;

-- 7. Monthly Trend for Total Orders
SELECT month_name, COUNT(DISTINCT order_id) AS Total_Orders
FROM pizza_sales
GROUP BY month_name
ORDER BY Total_Orders DESC;

-- 8. Percentage of Sales by Pizza Category
SELECT pizza_category, 
       ROUND(SUM(total_price), 2) AS Total_Sales,
       ROUND(SUM(total_price) * 100.0 / (SELECT SUM(total_price) FROM pizza_sales), 2) AS Percentage_Sales
FROM pizza_sales
GROUP BY pizza_category;

-- 9. Percentage of Sales by Pizza Size
SELECT pizza_size, 
       ROUND(SUM(total_price), 2) AS Total_Sales,
       ROUND(SUM(total_price) * 100.0 / (SELECT SUM(total_price) FROM pizza_sales), 2) AS Percentage_Sales
FROM pizza_sales
GROUP BY pizza_size;

-- 10. Total Pizzas Sold by Pizza Category
SELECT pizza_category, SUM(quantity) AS Total_Quantity_Sold
FROM pizza_sales
GROUP BY pizza_category
ORDER BY Total_Quantity_Sold DESC;

-- 11. Top 5 Best Sellers by Revenue
SELECT pizza_name, ROUND(SUM(total_price), 2) AS Total_Revenue
FROM pizza_sales
GROUP BY pizza_name
ORDER BY Total_Revenue DESC
LIMIT 5;

-- 12. Bottom 5 Worst Sellers by Revenue
SELECT pizza_name, ROUND(SUM(total_price), 2) AS Total_Revenue
FROM pizza_sales
GROUP BY pizza_name
ORDER BY Total_Revenue ASC
LIMIT 5;
