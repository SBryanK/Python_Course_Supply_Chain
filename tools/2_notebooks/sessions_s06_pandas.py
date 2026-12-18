"""Week 3, Session 6: pandas cleaning, ABC analysis and charts (self-study, built 18 Dec 2026).

The full cleaning log and ABC analysis from the old S3, and the merge check and charts from the old S4
(cold test, SQL, Power BI and project plan left out). Every expected number is in PLAN.md section 4.
"""
from nbkit import DATA_FILE, WORK_DIR, code, md, task

cells = [
    md("""# Session 6: Cleaning, ABC analysis and charts

Which products bring most of the money, and how do we show it so a manager gets it in five seconds?

*Data: Chen, D. (2012). Online Retail II. UCI Machine Learning Repository. https://doi.org/10.24432/C5CG6D. CC BY 4.0.*"""),

    md("## Load and look first\n\nSession 5 cleaned in four steps. Today we do all of them and keep a log."),
    code(f'''import pandas as pd
import matplotlib.pyplot as plt

sales = pd.read_csv("{DATA_FILE}")
sales.info()
sales.isna().sum()'''),
]

cells += task("write", "Percent of rows with no customer ID, rounded to 1 decimal. Expected: `34.4`",
              '''missing_pct = ____
missing_pct''',
              '''empty_ids = sales["Customer ID"].isna().sum()
missing_pct = round(100 * empty_ids / len(sales), 1)
missing_pct''')

cells += [
    code('''new_names = {
    "Invoice": "invoice",
    "StockCode": "stock_code",
    "Description": "description",
    "Quantity": "quantity",
    "InvoiceDate": "invoice_date",
    "Price": "price",
    "Customer ID": "customer_id",
    "Country": "country",
}
sales = sales.rename(columns=new_names)'''),

    md("""## The cleaning log

| Step | Rows left | Why |
|---|---|---|
| Start | 105,335 | |
| Drop duplicates | | |
| Remove cancelled invoices | | |
| Quantity above 0 | | |
| Price above 0 | | |
| Real products only | | |
| Remove the giant order | | |"""),
    code('''sales_clean = sales.drop_duplicates()
print(len(sales_clean))

is_cancelled = sales_clean["invoice"].str.startswith("C")
sales_clean = sales_clean[~is_cancelled]
print(len(sales_clean))'''),
]

cells += task("fill", "Quantity above 0, then price above 0. Expected: `102257`, `101933`",
              '''sales_clean = sales_clean[sales_clean["quantity"] ____ 0]
print(len(sales_clean))

sales_clean = sales_clean[sales_clean["price"] ____ 0]
print(len(sales_clean))''',
              '''sales_clean = sales_clean[sales_clean["quantity"] > 0]
print(len(sales_clean))

sales_clean = sales_clean[sales_clean["price"] > 0]
print(len(sales_clean))''')

cells += task("write", "Real products only: the stock code starts with a digit. Postage (`POST`) and fees do not. "
              "Expected: `101459`",
              '''sales_clean = ____
print(len(sales_clean))''',
              '''first_character = sales_clean["stock_code"].str[0]
sales_clean = sales_clean[first_character.str.isdigit()]
print(len(sales_clean))''')

cells += task("fix", "German rows with quantity above 100. In pandas, two rules need `&` and brackets, not `and`. "
              "Expected: `6`",
              '''big_german = sales_clean[sales_clean["country"] == "Germany" and sales_clean["quantity"] > 100]
len(big_german)''',
              '''big_german = sales_clean[(sales_clean["country"] == "Germany") & (sales_clean["quantity"] > 100)]
len(big_german)''')

cells += [
    md("## New columns and the giant order\n\nYou met this order in Session 3: 74,215 jars, cancelled 16 minutes later."),
    code('''sales_clean = sales_clean.copy()
sales_clean["revenue"] = sales_clean["quantity"] * sales_clean["price"]
sales_clean["invoice_date"] = pd.to_datetime(sales_clean["invoice_date"])
sales_clean["month"] = sales_clean["invoice_date"].dt.to_period("M")

giant_rows = sales[sales["invoice"].isin(["541431", "C541433"])]
giant_rows'''),
]

cells += task("write", "Remove invoice 541431, check `sales_clean.shape`, and print total revenue rounded to 2 decimals. "
              "Expected: `(101458, 10)` and `1876534.04`",
              '''sales_clean = ____
print(sales_clean.shape)
total_revenue = ____
print(total_revenue)''',
              '''sales_clean = sales_clean[sales_clean["invoice"] != "541431"]   # cancelled 16 minutes later
print(sales_clean.shape)
total_revenue = round(sales_clean["revenue"].sum(), 2)
print(total_revenue)''')

cells += [
    code(f'''sales_clean.to_csv("{WORK_DIR}sales_clean.csv", index=False)   # your clean table, for your own projects
print("Saved sales_clean.csv in your work folder")'''),

    md("## ABC analysis\n\nFirst, revenue per product, biggest first."),
    code('''revenue_by_product = sales_clean.groupby("stock_code")["revenue"].sum()
revenue_by_product = revenue_by_product.sort_values(ascending=False)
product_value = revenue_by_product.reset_index()   # the row labels become a column again
total_revenue = product_value["revenue"].sum()
print(product_value.shape)
product_value.head(3)'''),
]

cells += task("fill", "A running total of revenue with `.cumsum()`. Expected: the second running total is `82285.83`",
              '''product_value["running_total"] = product_value["revenue"].____()
product_value.head(3)''',
              '''product_value["running_total"] = product_value["revenue"].cumsum()
product_value.head(3)''')

cells += [
    md("""The running total divided by the total is the **cumulative share**. Class A is up to 80%, B up to 95%, C the rest.
80 and 95 are a habit, not a law."""),
    code('''product_value["cumulative_share"] = product_value["revenue"].cumsum() / total_revenue

def abc_class(cumulative_share):
    if cumulative_share <= 0.80:
        return "A"
    elif cumulative_share <= 0.95:
        return "B"
    else:
        return "C"

product_value["abc_class"] = product_value["cumulative_share"].apply(abc_class)
print((product_value["abc_class"] == "A").sum())'''),
]

cells += task("predict", "A product sits at a cumulative share of 0.90. Which class? Guess first.",
              '''# My guess:
abc_class(0.90)''')

cells += task("write", "Count class B and class C products, then print the class A finding with an f-string. "
              "Expected: `794`, `1601`, and `21.9% of products bring 80.0% of revenue`",
              '''print((product_value["abc_class"] == "B").sum())
print((product_value["abc_class"] == "C").sum())

a_products = product_value[product_value["abc_class"] == "A"]
share_of_products = ____
share_of_revenue = ____
print(f"____")''',
              '''print((product_value["abc_class"] == "B").sum())
print((product_value["abc_class"] == "C").sum())

a_products = product_value[product_value["abc_class"] == "A"]
share_of_products = round(100 * len(a_products) / len(product_value), 1)
share_of_revenue = round(100 * a_products["revenue"].sum() / total_revenue, 1)
print(f"{share_of_products}% of products bring {share_of_revenue}% of revenue")''')

cells += [
    md("""## Merge: JOIN in pandas

`product_value` has codes but no names. `merge` brings the names in, like `JOIN` in Session 4. Check the row count."""),
    code('''names_both = sales_clean[["stock_code", "description"]].drop_duplicates()
print(len(product_value))'''),
]

cells += task("predict", "After this merge, will the table have more, fewer or the same 3,066 rows? Guess first.",
              '''# My guess:
merged_first = product_value.merge(names_both, on="stock_code", how="left")
print(len(merged_first))''')

cells += [
    md("Some codes have two names, so their rows doubled. Keep one name per code, then merge again."),
    code('''product_names = sales_clean[["stock_code", "description"]].drop_duplicates(subset="stock_code")
product_value = product_value.merge(product_names, on="stock_code", how="left")
print(len(product_value))   # 3066 again'''),

    md("## Charts\n\nThe title says the finding, not the chart type."),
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

cells += task("fill", "Draw the daily line chart with a finding title, then print the best day and its revenue. "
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
    md("""## The answer in three sentences

The answer, the number, and what you would do.

*My answer:*

*The number:*

*What I would do:*"""),

    md("""## Why does this happen?

A filter like `sales[sales["quantity"] > 0]` makes a new table. The original `sales` does not change until you save the
result with `=`. That is why every cleaning step starts with `sales_clean = ...`.
For an analyst: keep the raw table untouched, so you can always check a number against the original."""),
]

SESSION = {
    "folder": "s06_cleaning_abc_charts",
    "title": "Session 6: Cleaning, ABC analysis and charts",
    "cells": cells,
    "expect": ["34.4", "104360", "102471", "102257", "101933", "101459", "(101458, 10)", "1876534.04",
               "Saved sales_clean.csv", "(3066, 2)", "82285.83", "671", "'B'", "794\n1601",
               "21.9% of products bring 80.0% of revenue", "3107", "3066", "68", "2010-12-07 81454.99",
               "Netherlands 58182.55"],
}
