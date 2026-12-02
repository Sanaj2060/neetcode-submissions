-- Write your query below
SELECT customer_id, customer_name FROM CUSTOMERS C WHERE EXISTS (SELECT 1 FROM ORDERS O WHERE O.customer_id = C.customer_id AND O.product_name = 'A')
AND EXISTS (SELECT 1 FROM ORDERS O WHERE O.customer_id = C.customer_id AND O.product_name = 'B')
AND NOT EXISTS (SELECT 1 FROM ORDERS O WHERE O.customer_id = C.customer_id AND O.product_name = 'C') ORDER BY customer_name;