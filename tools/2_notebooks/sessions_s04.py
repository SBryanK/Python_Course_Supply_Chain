from nbkit import md, code, task, WORK_DIR

cells = [
    md("""# Session 4: Merging Tables, Charts, SQL, Power BI and Project Plan

How do we show the finding so a manager gets it in five seconds, and what question will you answer in your project?"""),

    md("## Load your tables\n\nThe shapes must be `(101458, 10)` and `(3066, 4)`."),
    code(f'''import pandas as pd
import matplotlib.pyplot as plt

sales_clean = pd.read_csv("{WORK_DIR}sales_clean.csv")
sales_clean["invoice_date"] = pd.to_datetime(sales_clean["invoice_date"])   # a CSV forgets dates
product_value = pd.read_csv("{WORK_DIR}product_value.csv")

print(sales_clean.shape)
print(product_value.shape)'''),

    md("## Merge: your VLOOKUP\n\nFirst try: a names table with every pair of code and description."),
    code('''names_both = sales_clean[["stock_code", "description"]].drop_duplicates()
print(len(product_value))'''),
]

cells += task("predict", "After this merge, will the table have more, fewer or the same 3,066 rows? Guess first.",
              '''# My guess:
merged_first = product_value.merge(names_both, on="stock_code", how="left")
print(len(merged_first))''')

cells += [
    code('''extra_rows = merged_first[merged_first["stock_code"].duplicated()]
print(len(extra_rows))

product_names = sales_clean[["stock_code", "description"]].drop_duplicates(subset="stock_code")
product_value = product_value.merge(product_names, on="stock_code", how="left")
print(len(product_value))   # must be 3066 again'''),
]

cells += task("fill", "Show the top 3 products with their names. Expected: REGENCY CAKESTAND 3 TIER on top",
              'product_value[["description", ____]].____(3)',
              'product_value[["description", "revenue"]].head(3)')

cells += [
    md("## Bar and line charts\n\nThe title says the finding, not the chart type."),
    code('''top10 = product_value.head(10).sort_values("revenue")

plt.figure(figsize=(10, 5))
plt.barh(top10["description"], top10["revenue"])
plt.title("The top 10 products are only 9.6% of revenue")
plt.xlabel("Revenue (pounds)")
plt.tight_layout()
plt.show()'''),
]

cells += task("fix", "This chart has no title, no labels, and one wrong column name (`Description`). Fix it so it draws.",
              '''top5 = product_value.head(5).sort_values("revenue")

plt.figure(figsize=(10, 4))
plt.barh(top5["Description"], top5["revenue"])
plt.tight_layout()
plt.show()''',
              '''top5 = product_value.head(5).sort_values("revenue")

plt.figure(figsize=(10, 4))
plt.barh(top5["description"], top5["revenue"])
plt.title("Five products bring about 7% of revenue")
plt.xlabel("Revenue (pounds)")
plt.ylabel("Product")
plt.tight_layout()
plt.show()''')

cells += [
    code('''sales_clean["invoice_day"] = sales_clean["invoice_date"].dt.date
daily_revenue = sales_clean.groupby("invoice_day")["revenue"].sum()
print(len(daily_revenue))'''),
]

cells += task("fill", "Draw the daily line chart with a finding title and two axis labels, then print the best day and its revenue. "
              "Expected: `2010-12-07` and `81454.99`",
              '''plt.figure(figsize=(10, 4))
plt.____(daily_revenue.index, daily_revenue.values)
plt.title(____)
plt.xlabel("Day")
plt.ylabel("Revenue (pounds)")
plt.tight_layout()
plt.show()

print(daily_revenue.idxmax(), round(daily_revenue.max(), 2))''',
              '''plt.figure(figsize=(10, 4))
plt.plot(daily_revenue.index, daily_revenue.values)
plt.title("Revenue peaked in the first week of December")
plt.xlabel("Day")
plt.ylabel("Revenue (pounds)")
plt.tight_layout()
plt.show()

print(daily_revenue.idxmax(), round(daily_revenue.max(), 2))''')

cells += task("case", "A sales manager wants to visit one country outside the UK. Show the top 5 countries outside "
              "the UK in a bar chart with a finding title, and print the top one. Expected: `Netherlands 58182.55`",
              '''revenue_by_country = sales_clean.groupby("country")["revenue"].sum()
outside_uk = ____
top_countries = ____

# Your chart here''',
              '''revenue_by_country = sales_clean.groupby("country")["revenue"].sum()
outside_uk = revenue_by_country[revenue_by_country.index != "United Kingdom"]
top_countries = outside_uk.sort_values(ascending=False).head(5)
print(top_countries.index[0], round(top_countries.iloc[0], 2))

top_sorted = top_countries.sort_values()
plt.figure(figsize=(8, 4))
plt.barh(top_sorted.index, top_sorted.values)
plt.title("Outside the UK, the Netherlands and Ireland lead")
plt.xlabel("Revenue (pounds)")
plt.ylabel("Country")
plt.tight_layout()
plt.show()''')

cells += [
    md("## SQL: ask a database\n\nSQLite lives inside Python, so there is nothing to install."),
    code('''import sqlite3

columns_for_sql = ["invoice", "stock_code", "description", "quantity", "price", "country", "revenue"]
sql_table = sales_clean[columns_for_sql]

connection = sqlite3.connect(":memory:")
sql_table.to_sql("sales", connection, index=False)'''),
]

cells += task("predict", "Read the query first. What will it return: how many rows, which columns? Then run it.",
              '''# My guess:
query = """
SELECT country, SUM(revenue) AS total_revenue
FROM sales
GROUP BY country
ORDER BY total_revenue DESC
LIMIT 5
"""
pd.read_sql_query(query, connection)''')

cells += task("fill", "Total revenue of Germany (`WHERE` and single quotes), and the 3 rows with the biggest revenue. "
              "Expected: `37365.63`, and invoice `540815` with `6539.4`",
              '''query_de = """
SELECT SUM(revenue) AS germany_revenue
FROM sales
____ country = ____
"""
print(pd.read_sql_query(query_de, connection))

query_top3 = """
SELECT invoice, description, revenue
FROM sales
ORDER BY revenue ____
LIMIT ____
"""
pd.read_sql_query(query_top3, connection)''',
              '''query_de = """
SELECT SUM(revenue) AS germany_revenue
FROM sales
WHERE country = 'Germany'
"""
print(pd.read_sql_query(query_de, connection))

query_top3 = """
SELECT invoice, description, revenue
FROM sales
ORDER BY revenue DESC
LIMIT 3
"""
pd.read_sql_query(query_top3, connection)''')

cells += task("fix", "This query forgot which table to ask. Fix it. Expected: `1876534.04`",
              '''query = """
SELECT ROUND(SUM(revenue), 2) AS total_revenue
"""
pd.read_sql_query(query, connection)''',
              '''query = """
SELECT ROUND(SUM(revenue), 2) AS total_revenue
FROM sales
"""
pd.read_sql_query(query, connection)''')

cells += task("write", "How many different orders did Germany place (`COUNT(DISTINCT invoice)`), and how many countries "
              "are in the data? Expected: `79` and `31`",
              '''query_orders = """
____
"""
print(pd.read_sql_query(query_orders, connection))
print(sales_clean["country"].nunique())''',
              '''query_orders = """
SELECT COUNT(DISTINCT invoice) AS german_orders
FROM sales
WHERE country = 'Germany'
"""
print(pd.read_sql_query(query_orders, connection))
print(sales_clean["country"].nunique())''')

cells += task("case", "Menu option 2 starts here. The top 5 products of the Netherlands by revenue, in SQL. "
              "Expected: `ROUND SNACK BOXES SET OF4 WOODLAND` on top with `1958.4`",
              '''query = """
SELECT description, SUM(revenue) AS total_revenue
FROM sales
____
"""
pd.read_sql_query(query, connection)''',
              '''query = """
SELECT description, SUM(revenue) AS total_revenue
FROM sales
WHERE country = 'Netherlands'
GROUP BY description
ORDER BY total_revenue DESC
LIMIT 5
"""
pd.read_sql_query(query, connection)''')

cells += [
    md("""## Power BI, Case Hunt and Your Project Plan

**Power BI (at home):** Open Power BI Desktop, load `product_value.csv`, make one bar chart and one total revenue card, save and send a screenshot.

**Case hunt (due Session 5):** Find one real supply chain case and answer the five points in `case_hunt_template.pdf`.

**Project menu (choose one or write your own in `project_plan.pdf`):**
1. Is class A revenue steady month to month?
2. Which country outside the UK buys the most, and what are its top 5 products?
3. How big are cancellations, and which products get cancelled most? (`cancellations.csv`)
4. A reorder point for the top 5 products, with your own lead time and safety stock assumptions.

- **My question:**
- **Columns I need:**
- **Steps:**
- **The chart I expect:**
- **The decision it helps:**"""),
    code("print(list(sales_clean.columns))"),

    md("## Extra (homework)"),
]

cells += task("extra", "The same top 5 countries outside the UK with `seaborn.barplot`.",
              '''import seaborn as sns

top_table = top_countries.reset_index()
# Your seaborn chart here''',
              '''import seaborn as sns

top_table = top_countries.reset_index()
sns.barplot(data=top_table, x="revenue", y="country")
plt.title("Outside the UK, the Netherlands and Ireland lead")
plt.xlabel("Revenue (pounds)")
plt.ylabel("Country")
plt.tight_layout()
plt.show()''')

cells += task("extra", "Revenue per country for countries with more than 30000 pounds only, using `HAVING` in SQL. "
              "Expected: 5 countries (`France` at the bottom)",
              '''query = """
SELECT country, SUM(revenue) AS total_revenue
FROM sales
GROUP BY country
____
ORDER BY total_revenue DESC
"""
pd.read_sql_query(query, connection)''',
              '''query = """
SELECT country, SUM(revenue) AS total_revenue
FROM sales
GROUP BY country
HAVING total_revenue > 30000
ORDER BY total_revenue DESC
"""
pd.read_sql_query(query, connection)''')

SESSION = {
    "folder": "s04_merge_charts_sql_project_plan",
    "cells": cells,
    "expect": ["(101458, 10)", "(3066, 4)", "3107", "41", "3066", "REGENCY CAKESTAND 3 TIER", "68", "2010-12-07",
               "81454.99", "Netherlands 58182.55", "United Kingdom", "37365.63", "540815", "6539.4",
               "1876534.04", "79", "31", "ROUND SNACK BOXES SET OF4 WOODLAND", "1958.4", "France"],
}
