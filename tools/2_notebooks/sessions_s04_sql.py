"""Week 2, Session 4: SQL groups and joins (built 18 Dec 2026).

GROUP BY, HAVING, NULL, and JOIN of order_lines to orders. The story question is the one Week 3 answers again
in pandas: which countries outside the UK buy the most? Every expected value was computed on the database.
"""
from nbkit import DB_FILE, code, md, task

REAL = "l.quantity > 0 AND l.price > 0 AND l.invoice NOT LIKE 'C%'"

cells = [
    md("""# Session 4: SQL groups and joins

Which countries outside the UK buy the most from our shop?

*Data: Chen, D. (2012). Online Retail II. UCI Machine Learning Repository. https://doi.org/10.24432/C5CG6D. CC BY 4.0.*"""),

    code(f'''import sqlite3

connection = sqlite3.connect("{DB_FILE}")

# The same helper as Session 3: send one query, print the column names, then each row.
def run(query):
    result = connection.execute(query)
    names = []
    for column in result.description:
        names.append(column[0])
    print(names)
    for row in result.fetchall():
        print(row)'''),

    md("""## GROUP BY: a PivotTable in SQL

`GROUP BY country` puts the rows into one group per country. Then `COUNT(*)` or `SUM(...)` works once per group."""),
    code('''run("""
SELECT country, COUNT(*) AS orders
FROM orders
GROUP BY country
ORDER BY orders DESC
LIMIT 5
""")'''),
]

cells += task("predict", "Remove `LIMIT 5`. How many rows come back now? (Session 3 counted the different countries.) Guess first.",
              '''# My guess:
run("""
SELECT country, COUNT(*) AS orders
FROM orders
GROUP BY country
ORDER BY orders DESC
""")''')

cells += task("fill", "Units sold per product, top 5. Only lines with quantity above 0. "
              "Expected: `MEDIUM CERAMIC TOP STORAGE JAR` with `74215` on top, and a strange second row",
              '''run("""
SELECT description, SUM(quantity) AS units
FROM order_lines
WHERE quantity > 0
GROUP BY ____
ORDER BY units ____
LIMIT 5
""")''',
              '''run("""
SELECT description, SUM(quantity) AS units
FROM order_lines
WHERE quantity > 0
GROUP BY description
ORDER BY units DESC
LIMIT 5
""")''')

cells += [
    md("""## NULL: an empty cell

The second row says `None`: those lines have no description. In SQL an empty cell is `NULL`.
`= NULL` does not work. Write `IS NULL` or `IS NOT NULL`."""),
]

cells += task("fill", "Run the top 5 again without the empty descriptions. Expected: `WHITE HANGING HEART T-LIGHT HOLDER` "
              "with `11289` in second place",
              '''run("""
SELECT description, SUM(quantity) AS units
FROM order_lines
WHERE quantity > 0 AND description ____
GROUP BY description
ORDER BY units DESC
LIMIT 5
""")''',
              '''run("""
SELECT description, SUM(quantity) AS units
FROM order_lines
WHERE quantity > 0 AND description IS NOT NULL
GROUP BY description
ORDER BY units DESC
LIMIT 5
""")''')

cells += [
    md("""## HAVING: filter the groups

`WHERE` filters rows before grouping. `HAVING` filters the groups after. In Excel: filter the PivotTable result."""),
]

cells += task("fix", "This query puts a group rule in `WHERE`. Read the error, then move the rule to `HAVING` "
              "(after `GROUP BY`). Expected: 3 countries, `United Kingdom`, `Germany`, `France`",
              '''run("""
SELECT country, COUNT(*) AS orders
FROM orders
WHERE COUNT(*) > 50
GROUP BY country
ORDER BY orders DESC
""")''',
              '''run("""
SELECT country, COUNT(*) AS orders
FROM orders
GROUP BY country
HAVING COUNT(*) > 50
ORDER BY orders DESC
""")''')

cells += [
    md("""## JOIN: bring two tables together

`order_lines` has the money but no country. `orders` has the country. Both have `invoice`.
`JOIN ... ON` matches the rows with the same invoice, like VLOOKUP. `AS l` and `AS o` are short nicknames,
so `l.invoice` means "invoice from order_lines"."""),
]

cells += task("fix", "This query asks `order_lines` for a column it does not have. Read the error. Then run the JOIN below it.",
              '''run("SELECT invoice, country FROM order_lines LIMIT 3")''',
              '''run("SELECT invoice, description FROM order_lines LIMIT 3")   # order_lines has no country''')

cells += [
    code('''run("""
SELECT l.invoice, o.country, l.description, l.quantity
FROM order_lines AS l
JOIN orders AS o ON l.invoice = o.invoice
LIMIT 3
""")'''),
]

cells += task("predict", "Always check the row count after a join. `order_lines` has 105,335 rows. "
              "Will the joined table have more, fewer or the same? Guess first.",
              '''# My guess:
run("""
SELECT COUNT(*)
FROM order_lines AS l
JOIN orders AS o ON l.invoice = o.invoice
""")''')

cells += task("case", "Our question. Revenue per country for real sales only, biggest first, top 6. "
              f"Real sales: `{REAL}`. Expected: `United Kingdom` first, then `Netherlands` with `58407.55`",
              f'''run("""
SELECT o.country, ROUND(SUM(l.quantity * l.price), 2) AS revenue
FROM order_lines AS l
JOIN orders AS o ON l.invoice = o.invoice
WHERE {REAL}
GROUP BY ____
ORDER BY ____
LIMIT 6
""")''',
              f'''run("""
SELECT o.country, ROUND(SUM(l.quantity * l.price), 2) AS revenue
FROM order_lines AS l
JOIN orders AS o ON l.invoice = o.invoice
WHERE {REAL}
GROUP BY o.country
ORDER BY revenue DESC
LIMIT 6
""")''')

cells += task("write", "Now only outside the UK, top 5. Add one more rule to the `WHERE`. "
              "Expected: `Netherlands 58407.55`, `EIRE 44186.19`, `Germany 41733.03`, `France 35872.39`, `Australia 24745.98`",
              '''run("""
____
""")''',
              f'''run("""
SELECT o.country, ROUND(SUM(l.quantity * l.price), 2) AS revenue
FROM order_lines AS l
JOIN orders AS o ON l.invoice = o.invoice
WHERE {REAL} AND o.country <> 'United Kingdom'
GROUP BY o.country
ORDER BY revenue DESC
LIMIT 5
""")''')

cells += task("extra", "Germany in one row: number of orders (`COUNT(DISTINCT l.invoice)`) and revenue, real sales only. "
              "Expected: `80` orders and `41733.03`",
              '''run("""
____
""")''',
              f'''run("""
SELECT COUNT(DISTINCT l.invoice) AS orders, ROUND(SUM(l.quantity * l.price), 2) AS revenue
FROM order_lines AS l
JOIN orders AS o ON l.invoice = o.invoice
WHERE {REAL} AND o.country = 'Germany'
""")''')

cells += task("extra", "Revenue per month. `SUBSTR(o.invoice_date, 1, 7)` keeps the first 7 characters, for example `2010-12`. "
              "Expected: `823746.14`, `691364.56`, `523631.89`",
              f'''run("""
SELECT SUBSTR(o.invoice_date, 1, 7) AS month, ROUND(SUM(l.quantity * l.price), 2) AS revenue
FROM order_lines AS l
JOIN orders AS o ON l.invoice = o.invoice
WHERE {REAL}
GROUP BY ____
ORDER BY month
""")''',
              f'''run("""
SELECT SUBSTR(o.invoice_date, 1, 7) AS month, ROUND(SUM(l.quantity * l.price), 2) AS revenue
FROM order_lines AS l
JOIN orders AS o ON l.invoice = o.invoice
WHERE {REAL}
GROUP BY month
ORDER BY month
""")''')

cells += [
    md("""## The answer in three sentences

Write it the way you would tell a manager: the answer, the number, and what you would do.

*My answer:*

*The number:*

*What I would do:*"""),

    md("""## The full order of the words

`SELECT` columns, `FROM` a table, `JOIN` another table `ON` a key, `WHERE` row rules, `GROUP BY` a column,
`HAVING` group rules, `ORDER BY` a column, `LIMIT` rows.

**Next:** Week 3 answers the same question with NumPy and pandas."""),

    md("""## Why does this happen?

The join kept 105,335 rows because every invoice appears exactly once in `orders`.
If the key appeared twice on the right side, every matching line would appear twice and the money would double.
For an analyst: count the rows before and after every join, and know which table has one row per key."""),
]

SESSION = {
    "folder": "s04_sql_groups_joins",
    "title": "Session 4: SQL groups and joins",
    "cells": cells,
    "expect": ["('United Kingdom', 4471)", "('Germany', 114)", "74215", "(None, 14582)", "11289", "('France', 90)",
               "(105335,)", "('Netherlands', 58407.55)", "('EIRE', 44186.19)", "('Australia', 24745.98)",
               "(80, 41733.03)", "823746.14", "691364.56", "523631.89"],
}
