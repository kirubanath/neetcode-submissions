-- Write your query below

Select c.customer_id, c.customer_name From customers c
Where
    c.customer_id IN
        (Select customer_id From orders Where product_name = 'A')
    AND
    c.customer_id IN
        (Select customer_id From orders Where product_name = 'B')
    AND
    c.customer_id NOT IN
        (Select customer_id From orders Where product_name = 'C')
Order By customer_name ASC