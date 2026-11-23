from nbkit import md, code, task, blank, DATA_FILE, WORK_DIR

cells = [
    md("""# Session 3: Cleaning Data, Groupby and ABC Analysis

What does clean data look like, and which products bring most of the money?

*Data: Chen, D. (2012). Online Retail II. UCI Machine Learning Repository. https://doi.org/10.24432/C5CG6D. CC BY 4.0.*"""),

    md("## Load and look first"),
    code(f'''import pandas as pd
sales = pd.read_csv("{DATA_FILE}")
sales.head()'''),
]

cells += task("predict", "What will `sales.shape` print? Guess first.", "# My guess:\nsales.shape")

cells += [
    code('''sales.info()
sales.isna().sum()'''),
]

cells += task("write", "Percent of rows with no customer ID, rounded to 1 decimal. Expected: `34.4`",
              '''missing_pct = ____
missing_pct''',
              '''empty_ids = sales["Customer ID"].isna().sum()
missing_pct = round(100 * empty_ids / len(sales), 1)
missing_pct''')

cells += [
    md("## Short names"),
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
sales = sales.rename(columns=new_names)
sales.head(3)'''),
]

cells += task("fill", "Rows per country, biggest first.",
              'sales["country"].____().head(5)',
              'sales["country"].value_counts().head(5)')

cells += [
    md("""## The cleaning log and rules

| Step | Rows left | Why |
|---|---|---|
| Start | 105,335 | |
| Drop duplicates | | |
| Remove cancelled invoices | | |
| Quantity above 0 | | |
| Price above 0 | | |
| Real products only | | |
| Remove the giant order | | |"""),
    code('''is_cancelled = sales["invoice"].str.startswith("C")
cancellations = sales[is_cancelled]          # kept for the project later

sales_clean = sales.drop_duplicates()
print(len(sales_clean))

sales_clean = sales_clean[~sales_clean["invoice"].str.startswith("C")]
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

cells += task("write", "Real products only: the stock code starts with a digit. Expected: `101459`",
              '''sales_clean = ____
print(len(sales_clean))''',
              '''first_character = sales_clean["stock_code"].str[0]
sales_clean = sales_clean[first_character.str.isdigit()]
print(len(sales_clean))''')

cells += task("fix", "German rows with quantity above 100. Expected: `6`",
              '''big_german = sales_clean[sales_clean["country"] == "Germany" and sales_clean["quantity"] > 100]
len(big_german)''',
              '''big_german = sales_clean[(sales_clean["country"] == "Germany") & (sales_clean["quantity"] > 100)]
len(big_german)''')

cells += [
    md("## New columns and the giant order"),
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
    code(f'''sales_clean.to_csv("{WORK_DIR}sales_clean.csv", index=False)
cancellations.to_csv("{WORK_DIR}cancellations.csv", index=False)
germany_sales = sales_clean[sales_clean["country"] == "Germany"]
print("Saved two files in your work folder", germany_sales.shape)'''),

    md("## Groupby and ABC analysis"),
    code('''revenue_by_product = sales_clean.groupby("stock_code")["revenue"].sum()
revenue_by_product = revenue_by_product.sort_values(ascending=False)
print(len(revenue_by_product))
revenue_by_product.head()'''),
]

cells += task("fill", "Revenue per country, biggest first. Expected: `United Kingdom` on top with `1591694.5`",
              '''revenue_by_country = sales_clean.groupby(____)["revenue"].____()
revenue_by_country = revenue_by_country.sort_values(ascending=False)
revenue_by_country.head(5)''',
              '''revenue_by_country = sales_clean.groupby("country")["revenue"].sum()
revenue_by_country = revenue_by_country.sort_values(ascending=False)
revenue_by_country.head(5)''')

cells += task("fix", "Germany's revenue. One name is wrong since the rename. Expected: `37365.63`",
              '''german_check = sales_clean.groupby("Country")["revenue"].sum()
round(german_check["Germany"], 2)''',
              '''german_check = sales_clean.groupby("country")["revenue"].sum()
round(german_check["Germany"], 2)''')

cells += [
    md("## Running total and cumulative share\n\n`reset_index()` turns the row labels back into a column."),
    code('''product_value = revenue_by_product.reset_index()
print(product_value.shape)
total_revenue = product_value["revenue"].sum()'''),
]

cells += task("fill", "A running total of revenue with `.cumsum()`. Expected: the second running total is `82285.83`",
              '''product_value["running_total"] = product_value["revenue"].____()
product_value.head(3)''',
              '''product_value["running_total"] = product_value["revenue"].cumsum()
product_value.head(3)''')

cells += [
    md("## ABC classes\n\nThe running total divided by the total is the **cumulative share**. 80 and 95 are a habit, not a law."),
    code('''product_value["cumulative_share"] = product_value["revenue"].cumsum() / total_revenue
product_value = product_value.drop(columns="running_total", errors="ignore")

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

cells += task("write", "Count class B and class C products, then print the class A finding sentence with an f-string. "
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
    code(f'''product_value.to_csv("{WORK_DIR}product_value.csv", index=False)
print("Saved product_value.csv")'''),

    md("""## Cold test (20 minutes)

Notes and this notebook are allowed. Your teacher stays silent.

Find the top country by revenue. Then show its revenue for each month, with the `month` column.
Then write one sentence: what does it tell a manager?"""),
    blank("# Your cold test code\n",
          '''top_country = revenue_by_country.index[0]
print(top_country)

top_country_sales = sales_clean[sales_clean["country"] == top_country]
revenue_by_month = top_country_sales.groupby("month")["revenue"].sum()
print(revenue_by_month)'''),
    md("*My sentence:*"),

    md("## Extra (homework)"),
]

cells += task("extra", "The German warehouse asks: how many orders, and the average revenue per order? "
              "Expected: `79` orders, `472.98` per order",
              '''german_orders = ____
revenue_per_order = ____
print(german_orders, revenue_per_order)''',
              '''german_orders = germany_sales["invoice"].nunique()
revenue_per_order = round(germany_sales["revenue"].sum() / german_orders, 2)
print(german_orders, revenue_per_order)''')

cells += task("extra", "Revenue for each month, for all countries, and top 10 products' share of revenue. "
              "Expected: `775572.23`, `593178.39`, `507783.42` and `9.62`",
              '''monthly_revenue = ____
print(monthly_revenue)
top10_share = ____
print(top10_share)''',
              '''monthly_revenue = sales_clean.groupby("month")["revenue"].sum()
print(monthly_revenue)
top10_share = round(100 * product_value["revenue"].head(10).sum() / total_revenue, 2)
print(top10_share)''')

SESSION = {
    "folder": "s03_cleaning_groupby_abc",
    "cells": cells,
    "expect": ["(105335, 8)", "34.4", "104360", "102471", "102257", "101933", "101459", "(101458, 10)",
               "1876534.04", "Saved two files", "(1514, 10)", "3066", "1591694.5", "37365.63", "(3066, 2)",
               "82285.83", "671", "'B'", "794\n1601", "21.9% of products bring 80.0% of revenue",
               "Saved product_value.csv", "United Kingdom", "705166.72", "468651.61", "417876.17",
               "79 472.98", "775572.23", "9.62"],
}
