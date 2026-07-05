-- Total Sales
SELECT SUM(Sales) FROM sales;

-- Top Products
SELECT Product_Name, SUM(Sales) AS Total_Sales
FROM sales
GROUP BY Product_Name
ORDER BY Total_Sales DESC;

-- Region Sales
SELECT Region, SUM(Sales)
FROM sales
GROUP BY Region;