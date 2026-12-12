-- Write your query below
Select c.customer_id, c.customer_name From customers c
Where
    -- Bought product A
    c.customer_id IN
        (
            Select customer_id From orders
            Where product_name='A'
        ) 
    AND
    -- Bought product B
    c.customer_id IN
        (
            Select customer_id From orders
            Where product_name='B'
        ) 
    AND
    -- Did not buy product C
    c.customer_id NOT IN
        (
            Select customer_id From orders
            Where product_name='C'
        )

Order By c.customer_name ASC