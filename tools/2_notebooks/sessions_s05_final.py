"""Week 3, Session 5: NumPy and pandas basics (the last class, Fri 18 Dec 2026).

pandas starts from zero and builds on lists, loops and functions (S1, S2). SQL is Week 2 (S3, S4).
One story, the same as S4: which countries outside the UK buy the most? Every expected number was
computed from the lesson CSV.
"""
from nbkit import DATA_FILE, code, md, task

cells = [
    md("""# Session 5: NumPy and pandas basics

Which countries outside the UK buy the most from our shop? Session 4 asked SQL. Today we ask Python.

*Data: Chen, D. (2012). Online Retail II. UCI Machine Learning Repository. https://doi.org/10.24432/C5CG6D. CC BY 4.0.*

**Warm-up from Session 2.** The first seven order lines, as two lists."""),
    code('''quantities_list = [6, 6, 8, 6, 6, 2, 6]
prices_list = [2.55, 3.39, 2.75, 3.39, 3.39, 7.65, 4.25]

total_units = 0
for quantity in quantities_list:
    total_units = total_units + quantity
print(total_units)'''),
]

cells += task("predict", "What does `quantities_list * 2` print? Guess first. (It is not what most people expect.)",
              '''# My guess:
print(quantities_list * 2)''')

cells += [
    md("""## NumPy: math on a whole list at once

**NumPy** is a Python library for numbers. An **array** is like a list, but math works on every item in one step.
Excel version: you write a formula once and drag it down the column."""),
    code('''import numpy as np

quantities = np.array([6, 6, 8, 6, 6, 2, 6])
prices = np.array([2.55, 3.39, 2.75, 3.39, 3.39, 7.65, 4.25])

print(quantities * 2)'''),
]

cells += task("predict", "Two arrays of the same length, multiplied. What comes out: one number or seven? Guess first.",
              '''# My guess:
line_values = quantities * prices
print(line_values)''')

cells += task("fill", "Total units, average price (2 decimals) and the biggest line value. "
              "Expected: `40`, `3.91`, `25.5`",
              '''print(quantities.____())
print(round(prices.____(), 2))
print(line_values.____())''',
              '''print(quantities.sum())
print(round(prices.mean(), 2))
print(line_values.max())''')

cells += task("write", "Total value of all seven lines, rounded to 2 decimals. It is one line of code, no loop. "
              "Expected: `139.12`",
              '''order_total = ____
print(order_total)''',
              '''order_total = round(line_values.sum(), 2)
print(order_total)''')

cells += [
    md("""## Filter with a True/False question

A **mask** asks the same question of every item. Each answer is `True` or `False`.
Put the mask in square brackets and you keep only the `True` items."""),
    code('''is_big = line_values > 20
print(is_big)
print(line_values[is_big])'''),
]

cells += task("fill", "How many lines are worth more than 20 pounds? `True` counts as 1. And which quantities are below 6? "
              "Expected: `5` and `[2]`",
              '''print(is_big.____())

is_small = quantities ____ 6
print(quantities[____])''',
              '''print(is_big.sum())

is_small = quantities < 6
print(quantities[is_small])''')

cells += task("fix", "Read the last line of the error. Both arrays must have the same length. Fix it by adding the "
              "missing price, `2.75`. Expected: `[15.3  20.34 22.  ]`",
              '''first_quantities = np.array([6, 6, 8])
first_prices = np.array([2.55, 3.39])
print(first_quantities * first_prices)''',
              '''first_quantities = np.array([6, 6, 8])
first_prices = np.array([2.55, 3.39, 2.75])
print(first_quantities * first_prices)''')

cells += [
    md("""## pandas: a table in Python

**pandas** reads a whole file into a **DataFrame**, a table in pandas. From now on we just say "table".
Each column is a NumPy array with a name, so everything you just learned still works."""),
    code(f'''import pandas as pd

sales = pd.read_csv("{DATA_FILE}")
sales.head()'''),
]

cells += task("predict", "How many rows and columns does the file have? `shape` gives (rows, columns). Guess first.",
              "# My guess:\nsales.shape")

cells += [
    code('''# Short lowercase names are easier to type: old name -> new name
new_names = {
    "Invoice": "invoice",
    "StockCode": "stock_code",
    "Description": "description",
    "Quantity": "quantity",
    "InvoiceDate": "invoice_date",
    "Price": "price",
    "Customer ID": "customer_id",
    "Country": "country",
}
sales = sales.rename(columns=new_names)

file_quantities = sales["quantity"].head(7).to_numpy()
print(file_quantities)   # the same seven numbers as our array'''),
]

cells += [
    md("""## Clean in four short steps

Remove exact copies, cancelled orders (the invoice starts with `C`), and lines with no quantity or no price.
A filter is the same mask idea as in NumPy, now on a column."""),
    code('''sales_clean = sales.drop_duplicates()
print(len(sales_clean))

is_cancelled = sales_clean["invoice"].str.startswith("C")
sales_clean = sales_clean[~is_cancelled]   # ~ means "not"
print(len(sales_clean))'''),
]

cells += task("fill", "Keep quantity above 0, then price above 0. Expected: `102257`, then `101933`",
              '''sales_clean = sales_clean[sales_clean["quantity"] ____ 0]
print(len(sales_clean))

sales_clean = sales_clean[____ > 0]
print(len(sales_clean))''',
              '''sales_clean = sales_clean[sales_clean["quantity"] > 0]
print(len(sales_clean))

sales_clean = sales_clean[sales_clean["price"] > 0]
print(len(sales_clean))''')

cells += [
    code('''sales_clean = sales_clean.copy()   # Save As with a new name, so pandas knows this table is ours
# A new column is NumPy math on two columns
sales_clean["revenue"] = sales_clean["quantity"] * sales_clean["price"]
sales_clean[["description", "quantity", "price", "revenue"]].head(3)'''),
]

cells += task("write", "Total revenue and the average revenue per line, both rounded to 2 decimals. "
              "Expected: `2033809.9` and `19.95`",
              '''total_revenue = ____
average_line = ____
print(total_revenue)
print(average_line)''',
              '''total_revenue = round(sales_clean["revenue"].sum(), 2)
average_line = round(sales_clean["revenue"].mean(), 2)
print(total_revenue)
print(average_line)''')

cells += [
    md("""## Group by country

`groupby` is a PivotTable: put the rows into groups, then add up one column per group."""),
    code('''revenue_by_country = sales_clean.groupby("country")["revenue"].sum()
revenue_by_country = revenue_by_country.sort_values(ascending=False)
revenue_by_country.head(5)'''),
]

cells += task("case", "Our question. Remove the UK and show the top 5 countries left, rounded to 2 decimals. "
              "Expected: `Netherlands` on top with `58407.55`",
              '''outside_uk = revenue_by_country[revenue_by_country.index ____ "United Kingdom"]
top5_outside_uk = ____
top5_outside_uk''',
              '''outside_uk = revenue_by_country[revenue_by_country.index != "United Kingdom"]
top5_outside_uk = outside_uk.head(5).round(2)
top5_outside_uk''')

cells += task("extra", "Germany only: how many lines, how many different orders (`nunique`), and the total revenue "
              "rounded to 2 decimals? Expected: `1584`, `80`, `41667.63`",
              '''germany = ____
print(len(germany))
print(germany["invoice"].____())
print(____)''',
              '''germany = sales_clean[sales_clean["country"] == "Germany"]
print(len(germany))
print(germany["invoice"].nunique())
print(round(germany["revenue"].sum(), 2))''')

cells += [
    md("""## Compare with Session 4

SQL in Session 4 said Germany 41,733.03 pounds. pandas says 41,667.63. Both are right for their rules:
`drop_duplicates()` removed 975 exact copies of lines, and SQL kept them. Always say which cleaning rules you used."""),
]

cells += [
    md("""## The answer in three sentences

Write your answer below, the way you would tell a manager. One sentence for the answer, one for the number, one for what to do.

*My answer:*

*The number:*

*What I would do:*"""),

    md("""## Same idea, three tools

| Task | NumPy | pandas | SQL (Week 2) |
|---|---|---|---|
| Add up | `values.sum()` | `table["revenue"].sum()` | `SUM(revenue)` |
| Keep some rows | `values[values > 20]` | `table[table["price"] > 0]` | `WHERE price > 0` |
| Per group | (not built for it) | `groupby("country")` | `GROUP BY country` |
| Sort | `np.sort(values)` (smallest first) | `sort_values(ascending=False)` | `ORDER BY ... DESC` |

**Next:** Session 6 cleans the data fully, finds the star products with ABC analysis, and draws charts.
Its total revenue is lower (1,876,534.04 pounds) because it also removes postage and fee lines and one giant order that was cancelled 16 minutes later."""),

    md("""## Why does this happen?

`quantities_list * 2` gave a list twice as long, but `quantities * 2` doubled every number.
A Python list is a general box that can hold text, numbers or anything, so `* 2` means "repeat the box".
A NumPy array holds only numbers, so `* 2` means math. For an analyst: use arrays or pandas columns for numbers, and keep plain lists for small, mixed things."""),
]

SESSION = {
    "folder": "s05_numpy_pandas_basics",
    "title": "Session 5: NumPy and pandas basics",
    "cells": cells,
    "expect": ["139.12", "3.91", "25.5", "[2]", "102257", "101933", "2033809.9", "19.95", "58407.55",
               "1584", "41667.63"],
}
