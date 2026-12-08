-- 1. Display all sales records
SELECT * FROM sales;


-- 2. Calculate total sales
SELECT SUM(Sales) AS Total_Sales
FROM sales;


-- 3. Calculate total profit
SELECT SUM(Profit) AS Total_Profit
FROM sales;


-- 4. Sales by category
SELECT
    Category,
    SUM(Sales) AS Total_Sales
FROM sales
GROUP BY Category;


-- 5. Profit by category
SELECT
    Category,
    SUM(Profit) AS Total_Profit
FROM sales
GROUP BY Category;


-- 6. Sales by region
SELECT
    Region,
    SUM(Sales) AS Total_Sales
FROM sales
GROUP BY Region
ORDER BY Total_Sales DESC;


-- 7. Profit by region
SELECT
    Region,
    SUM(Profit) AS Total_Profit
FROM sales
GROUP BY Region
ORDER BY Total_Profit DESC;


-- 8. Sales by customer segment
SELECT
    Segment,
    SUM(Sales) AS Total_Sales
FROM sales
GROUP BY Segment
ORDER BY Total_Sales DESC;


-- 9. Sales by sub-category
SELECT
    "Sub-Category",
    SUM(Sales) AS Total_Sales
FROM sales
GROUP BY "Sub-Category"
ORDER BY Total_Sales DESC;


-- 10. Find loss-making sub-categories
SELECT
    "Sub-Category",
    SUM(Profit) AS Total_Profit
FROM sales
GROUP BY "Sub-Category"
HAVING SUM(Profit) < 0
ORDER BY Total_Profit ASC;