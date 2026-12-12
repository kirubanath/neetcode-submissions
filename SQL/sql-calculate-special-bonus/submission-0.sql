-- Write your query below
Select 
    employee_id,
    Case
        When 
            employee_id %2 =1
            AND
            name NOT LIKE 'M%'
        Then salary
        Else 0
    End as bonus
From employees
Order By employee_id ASC