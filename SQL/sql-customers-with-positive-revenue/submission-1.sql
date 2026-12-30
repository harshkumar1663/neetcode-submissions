-- Write your query below
SELECT DISTINCT c.customer_id from customers c
WHERE c.revenue > 0 and c.year = 2020;