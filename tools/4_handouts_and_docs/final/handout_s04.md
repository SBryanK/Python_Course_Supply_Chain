# Session 4 handout: SQL groups and joins

Which countries outside the UK buy the most from our shop?

## GROUP BY and HAVING

```
SELECT country, COUNT(*) AS orders     -- one row per country
FROM orders
GROUP BY country                       -- a PivotTable
HAVING COUNT(*) > 50                   -- keep only big groups
ORDER BY orders DESC
```

`WHERE` filters rows before grouping. `HAVING` filters the groups after.

## NULL

An empty cell is `NULL` (Python shows `None`). Write `description IS NULL` or `description IS NOT NULL`, never `= NULL`.

## JOIN

`order_lines` has the money, `orders` has the country. Both have `invoice`.

```
SELECT o.country, ROUND(SUM(l.quantity * l.price), 2) AS revenue
FROM order_lines AS l
JOIN orders AS o ON l.invoice = o.invoice
WHERE l.quantity > 0 AND l.price > 0 AND l.invoice NOT LIKE 'C%'
  AND o.country <> 'United Kingdom'
GROUP BY o.country
ORDER BY revenue DESC
LIMIT 5
```

`AS l` and `AS o` are nicknames: `l.invoice` is the invoice from order_lines. Count the rows before and after every join.

## The full order of the words

SELECT, FROM, JOIN ... ON, WHERE, GROUP BY, HAVING, ORDER BY, LIMIT.

| Extra | Means |
|---|---|
| SUBSTR(o.invoice_date, 1, 7) | the first 7 characters, for example 2010-12 |
| COUNT(DISTINCT l.invoice) | number of different orders |

## Common errors

| Last line of the error | What it means |
|---|---|
| misuse of aggregate: COUNT() | A group rule is in WHERE. Move it to HAVING |
| ambiguous column name: invoice | Both tables have it. Write l.invoice or o.invoice |
| no such column: country | That table has no such column. JOIN the table that has it |
