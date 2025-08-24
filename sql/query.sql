(
    SELECT
        customer_id,
        full_name,
        sum(total_amount) AS total_amount
    FROM
    (
        SELECT 
            C.customer_id AS customer_id,
            concat(C.first_name, ' ', C.last_name) AS full_name,
            D.total_amount AS total_amount
        FROM banking.customers AS C
        LEFT OUTER JOIN banking.orders AS D
        ON C.customer_id = D.customer_id
    ) temp
    GROUP BY customer_id, full_name
) AS subquery