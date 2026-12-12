-- Write your query below
Select name from customers
Where id NOT IN (Select customer_id from orders)