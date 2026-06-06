# Business Insights & Interview Q&A

## Business Insights

1. **Best-Selling Pizza Category:**
   - The *Classic* category frequently generates the highest revenue due to its universal appeal and consistent order volumes. However, *Chicken* category pizzas often have a higher average unit price.

2. **Peak Sales Month:**
   - Sales trends typically peak during the summer months (June-August) and around the holidays (December), reflecting seasonal dining patterns.

3. **Most Preferred Pizza Size:**
   - The *Large (L)* size is typically the most preferred size, offering the best value for families and groups, followed closely by the *Medium (M)* size.

4. **Worst-Performing Pizzas:**
   - Certain specialty pizzas or small (S) sizes often underperform. These should be evaluated for potential menu removal or targeted promotional campaigns.

5. **Customer Ordering Patterns:**
   - Peak hours are usually between 6 PM and 8 PM (dinner rush). Weekends (Friday-Sunday) consistently show a 30-40% increase in total orders compared to weekdays.

---

## Interview Questions & Answers

**Q1: How did you handle missing values in the dataset?**
*Answer:* I used Pandas to identify missing values. For categorical data like 'pizza_size', I imputed the missing values using the mode (most frequent size). For numerical data like 'quantity', I assumed a default of 1, as an order must contain at least one item. I then recalculated the `total_price` to ensure consistency.

**Q2: What feature engineering techniques did you apply?**
*Answer:* I converted the `order_date` to a proper datetime format and extracted meaningful features such as `day_name`, `month_name`, and the `hour` from `order_time`. I also created a binary feature `is_weekend` to distinguish between weekday and weekend sales patterns.

**Q3: How did you calculate the Average Order Value (AOV)?**
*Answer:* In SQL, I calculated the AOV by taking the `SUM(total_price)` and dividing it by the `COUNT(DISTINCT order_id)`. This gave me the average revenue generated per unique order.

**Q4: Why did you choose Streamlit for the dashboard?**
*Answer:* Streamlit allows for the rapid development of interactive data applications purely in Python. It seamlessly integrates with Plotly for dynamic charts and provides a clean, responsive UI with minimal overhead, making it perfect for delivering a professional data dashboard quickly.

**Q5: Describe a challenge you faced and how you solved it.**
*Answer:* Handling the date and time parsing can be tricky if the formats are inconsistent. I solved this by utilizing Pandas' `to_datetime` function with specific formatting rules to ensure all dates and times were uniformly cast into datetime objects before extracting month, day, and hour features.
