# Session 3 handout: SQL basics

What is in our order system, and which order lines are the biggest?

## The database

`data/online_retail_ii_lesson.db` has two tables, like two Excel sheets.

| Table | One row per | Columns |
|---|---|---|
| orders | order (invoice) | invoice, invoice_date, customer_id, country |
| order_lines | product on an order | invoice, stock_code, description, quantity, price |

```
import sqlite3
connection = sqlite3.connect("../../data/online_retail_ii_lesson.db")

def run(query):                       # prints the column names, then each row
    result = connection.execute(query)
    names = []
    for column in result.description:
        names.append(column[0])
    print(names)
    for row in result.fetchall():
        print(row)
```

## The words

```
SELECT description, ROUND(quantity * price, 2) AS line_value   -- which columns, new ones with AS
FROM order_lines                                               -- which table
WHERE quantity > 0 AND invoice NOT LIKE 'C%'                   -- which rows
ORDER BY line_value DESC                                       -- sort, biggest first
LIMIT 5                                                        -- how many rows to show
```

| Write | Means |
|---|---|
| = , > , < , <> | equal, bigger, smaller, not equal |
| 'Germany' | text always in single quotes |
| LIKE 'C%' | starts with C (a cancelled order) |
| COUNT(*) | number of rows |
| SUM, AVG, MIN, MAX | total, average, smallest, biggest of a column |
| COUNT(DISTINCT country) | number of different values |

Dates are text like `'2011-01-01'`, and they sort correctly. A `SELECT` only reads: it never changes the database.

## Common errors

| Last line of the error | What it means |
|---|---|
| no such column: France | Text needs single quotes: 'France' |
| no such column: country | That table has no such column. Check which table has it |
| no such table | Check the table name: orders or order_lines |
| syntax error | A word is missing or in the wrong order. The order is SELECT, FROM, WHERE, ORDER BY, LIMIT |
