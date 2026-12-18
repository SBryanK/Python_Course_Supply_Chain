"""Week 2, Session 3: SQL basics (built 18 Dec 2026).

SQL comes before pandas, so it builds only on S1 and S2. The database (data/online_retail_ii_lesson.db, built by
tools/1_data/build_sqlite.py) has two tables, orders and order_lines, with the raw rows of the lesson CSV.
Every expected value was computed by running the query on that database.
"""
from nbkit import DB_FILE, code, md, task

cells = [
    md("""# Session 3: SQL basics

What is in our order system, and which order lines are the biggest?

*Data: Chen, D. (2012). Online Retail II. UCI Machine Learning Repository. https://doi.org/10.24432/C5CG6D. CC BY 4.0.*"""),

    md("""## A database is a set of tables

**SQL** is the language for asking a **database** a question. Most companies keep their orders in one.
Ours has two tables, like two Excel sheets: `orders` (one row per order) and `order_lines` (one row per product on an order).
**SQLite** is a small database that comes with Python, so there is nothing to install."""),
    code(f'''import sqlite3

connection = sqlite3.connect("{DB_FILE}")

# A function from Session 2: it sends one query and prints the column names, then each row.
def run(query):
    result = connection.execute(query)
    names = []
    for column in result.description:
        names.append(column[0])
    print(names)
    for row in result.fetchall():
        print(row)'''),

    md("""## SELECT and FROM

A **query** is one question. `SELECT` says which columns, `FROM` says which table, `LIMIT` says how many rows to show.
`*` means all columns."""),
    code('''run("SELECT * FROM order_lines LIMIT 5")'''),
]

cells += task("predict", "Now the other table. How many columns does `orders` have, and what are they? Guess first.",
              '''# My guess:
run("SELECT * FROM orders LIMIT 3")''')

cells += task("fill", "How many rows does each table have? `COUNT(*)` counts rows. Expected: `105335` lines and `4894` orders",
              '''run("SELECT COUNT(*) FROM ____")
run("SELECT ____ FROM orders")''',
              '''run("SELECT COUNT(*) FROM order_lines")
run("SELECT COUNT(*) FROM orders")''')

cells += [
    md("""## Choose columns and make a new one

List the columns you want, with commas. You can do math in `SELECT`, and `AS` gives the result a name.
A query can sit on several lines inside three quotes. That is easier to read."""),
    code('''run("""
SELECT description, quantity, price, quantity * price AS line_value
FROM order_lines
LIMIT 3
""")'''),
]

cells += task("fill", "Round the line value to 2 decimals with `ROUND(..., 2)`, like `round()` in Python. "
              "Expected: `15.3`, `20.34`, `22.0`",
              '''run("""
SELECT description, ____(quantity * price, ____) AS line_value
FROM order_lines
LIMIT 3
""")''',
              '''run("""
SELECT description, ROUND(quantity * price, 2) AS line_value
FROM order_lines
LIMIT 3
""")''')

cells += [
    md("""## WHERE: keep only some rows

`WHERE` is the filter in Excel. Compare with `=`, `>`, `<`, `<>` (not equal). Join two rules with `AND` or `OR`.
Text goes in single quotes: `'Germany'`."""),
    code('''run("""
SELECT invoice, description, quantity
FROM order_lines
WHERE quantity > 2000
""")'''),
]

cells += task("fill", "How many orders came from Germany? Expected: `114`",
              '''run("""
SELECT COUNT(*)
FROM orders
WHERE country = ____
""")''',
              '''run("""
SELECT COUNT(*)
FROM orders
WHERE country = 'Germany'
""")''')

cells += task("fix", "Read the last line of the error. SQL thinks `France` is a column name. Fix it. Expected: `90`",
              '''run("""
SELECT COUNT(*)
FROM orders
WHERE country = France
""")''',
              '''run("""
SELECT COUNT(*)
FROM orders
WHERE country = 'France'
""")''')

cells += task("write", "A cancelled order has an invoice that starts with C. `LIKE 'C%'` means \"starts with C\". "
              "Count the cancelled orders in `orders`, and the cancelled lines in `order_lines`. Expected: `805` and `1904`",
              '''run("""
____
""")''',
              '''run("""
SELECT COUNT(*)
FROM orders
WHERE invoice LIKE 'C%'
""")
run("""
SELECT COUNT(*)
FROM order_lines
WHERE invoice LIKE 'C%'
""")''')

cells += [
    md("""## ORDER BY: sort

`ORDER BY` sorts. Add `DESC` for biggest first. Without it, the smallest comes first.
You can sort by a name you made with `AS`."""),
    code('''run("""
SELECT invoice, description, quantity * price AS line_value
FROM order_lines
ORDER BY line_value DESC
LIMIT 5
""")'''),
]

cells += task("predict", "The top line is 77,183.60 pounds of jars. Now sort without `DESC`. "
              "What will the smallest lines look like? Guess first.",
              '''# My guess:
run("""
SELECT invoice, description, quantity * price AS line_value
FROM order_lines
ORDER BY line_value
LIMIT 3
""")''')

cells += [
    md("""The jar order `541431` was cancelled 16 minutes later by `C541433`. Big numbers need a second look before you trust them.

## Totals: SUM, AVG, MIN, MAX, COUNT

These work on a whole column. `COUNT(DISTINCT column)` counts the different values."""),
]

cells += task("fill", "Units and revenue of real sales only: quantity above 0, price above 0, and not cancelled "
              "(`NOT LIKE 'C%'`). Expected: `1030579` units and `2038742.59` pounds",
              '''run("""
SELECT SUM(quantity) AS units, ROUND(SUM(quantity * price), 2) AS revenue
FROM order_lines
WHERE quantity > 0 AND price ____ AND invoice ____
""")''',
              '''run("""
SELECT SUM(quantity) AS units, ROUND(SUM(quantity * price), 2) AS revenue
FROM order_lines
WHERE quantity > 0 AND price > 0 AND invoice NOT LIKE 'C%'
""")''')

cells += task("write", "How many different products (`stock_code`) and how many different countries are there? "
              "Expected: `3159` products and `31` countries",
              '''run("""
____
""")''',
              '''run("""
SELECT COUNT(DISTINCT stock_code)
FROM order_lines
""")
run("""
SELECT COUNT(DISTINCT country)
FROM orders
""")''')

cells += task("case", "The warehouse manager asks: what were the first and the last order dates, and how many orders came "
              "before 2011? Dates are text like `'2011-01-01'`, and text dates sort correctly. "
              "Expected: `2010-12-01 08:26:00`, `2011-02-28 17:04:00` and `2025` orders",
              '''run("""
SELECT ____(invoice_date), ____(invoice_date)
FROM orders
""")
run("""
SELECT COUNT(*)
FROM orders
WHERE ____
""")''',
              '''run("""
SELECT MIN(invoice_date), MAX(invoice_date)
FROM orders
""")
run("""
SELECT COUNT(*)
FROM orders
WHERE invoice_date < '2011-01-01'
""")''')

cells += task("extra", "Average price of the lines with a price above 0, rounded to 2 decimals. Expected: `5.35`",
              '''run("""
____
""")''',
              '''run("""
SELECT ROUND(AVG(price), 2)
FROM order_lines
WHERE price > 0
""")''')

cells += [
    md("""## The order of the words

| Word | Means | Excel |
|---|---|---|
| `SELECT` | which columns | choose columns |
| `FROM` | which table | which sheet |
| `WHERE` | which rows | filter |
| `ORDER BY ... DESC` | sort, biggest first | sort Z to A |
| `LIMIT 5` | first 5 rows | look at the top |

The order is always `SELECT`, `FROM`, `WHERE`, `ORDER BY`, `LIMIT`."""),

    md("""## Why does this happen?

Our real-sales total, 2,038,742.59 pounds, still holds the cancelled jar order and some fees, because we only filtered.
A `SELECT` only reads. It never changes the database, so you cannot break the data by asking a question.
For an analyst: write the cleaning rules in the `WHERE`, and say them out loud with every number you share."""),
]

SESSION = {
    "folder": "s03_sql_basics",
    "title": "Session 3: SQL basics",
    "cells": cells,
    "expect": ["(105335,)", "(4894,)", "15.3", "20.34", "(114,)", "(90,)", "(805,)", "(1904,)", "77183.6",
               "-77183.6", "(1030579, 2038742.59)", "(3159,)", "(31,)", "2011-02-28 17:04:00", "(2025,)", "(5.35,)"],
}
