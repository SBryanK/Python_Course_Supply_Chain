# SQL practice on our own data

Open a new cell under the Session 4 notebook (it already has `connection` and `run`). Write each query yourself first, then check the answer.

1. How many orders came from the Netherlands? *Answer: 15*
```sql
SELECT COUNT(*) FROM orders WHERE country = 'Netherlands'
```
2. The 3 biggest real order lines by value. *The third is FAIRY CAKE FLANNEL ASSORTED COLOUR, 6539.4. What are the first two, and why is the second one not a product?*
```sql
SELECT invoice, description, ROUND(quantity * price, 2) AS line_value
FROM order_lines
WHERE quantity > 0 AND price > 0 AND invoice NOT LIKE 'C%'
ORDER BY line_value DESC
LIMIT 3
```
3. Try it yourself: how many order lines have LUNCH BAG in the description? Hint: `LIKE '%LUNCH BAG%'`. *Answer: 1449*
4. Try it yourself: the 3 countries with the most different customers. Hint: `COUNT(DISTINCT customer_id)` and `GROUP BY country`. *Answer: United Kingdom 1572, Germany 43, France 38*
5. Try it yourself: how many orders per month? Hint: `SUBSTR(invoice_date, 1, 7)`. *Answer: 2010-12 2025, 2011-01 1476, 2011-02 1393*
6. Try it yourself: the revenue of France, with a JOIN and the same three filters as question 2. *Answer: 35872.39*

More free practice: sqlbolt.com, sql-practice.com.
