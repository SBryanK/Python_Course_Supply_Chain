# Intro to SQL (one page)

SQL is the language for asking a database a question. Most company systems (ERP, WMS, order systems) keep their data in databases, so SQL is often the first tool an analyst uses to get the data out. Week 2 of this course is SQL.

## Our database

`data/online_retail_ii_lesson.db` is a SQLite file. SQLite lives inside Python, so you install nothing. It has two tables:

| Table | One row per | Columns |
|---|---|---|
| `orders` | order (invoice) | invoice, invoice_date, customer_id, country |
| `order_lines` | product on an order | invoice, stock_code, description, quantity, price |

The two tables share the column `invoice`. That is how a JOIN links them.

## The order of the words

```sql
SELECT o.country, ROUND(SUM(l.quantity * l.price), 2) AS revenue
FROM order_lines AS l
JOIN orders AS o ON l.invoice = o.invoice
WHERE l.quantity > 0 AND l.price > 0 AND l.invoice NOT LIKE 'C%'
GROUP BY o.country
ORDER BY revenue DESC
LIMIT 5
```

This gives the five countries with the most revenue. The first row is United Kingdom, 1,739,586.91.

| SQL | What it does | pandas (Week 3) |
|---|---|---|
| `SELECT ... FROM` | choose columns from a table | `df[["a", "b"]]` |
| `WHERE` | keep the rows that match | `df[df["country"] == "France"]` |
| `GROUP BY` | one row per group | `groupby` |
| `HAVING` | filter the groups | filter after `groupby` |
| `JOIN ... ON` | link two tables | `merge` |
| `ORDER BY ... DESC` | sort, biggest first | `sort_values(ascending=False)` |
| `LIMIT 5` | keep the first 5 rows | `head(5)` |

## Run it in Python

The Session 3 and 4 notebooks connect to the file and give you a small helper, `run(query)`, that prints the column names and the rows. A query only reads: it never changes the database.

**MySQL, PostgreSQL and SQL Server** are other SQL databases. They run on a server. The basic queries in this course look almost the same there.

**Practise** (free, in the browser): sqlbolt.com and sql-practice.com. More practice questions on our own data: `sql_playground`.
