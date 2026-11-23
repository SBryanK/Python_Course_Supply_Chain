from nbkit import md, code, task, blank, WORK_DIR

cells = [
    md("""# Session 5: Project Work, Checks, Final Charts, GitHub and Reflection

Your own question today: check your numbers, polish your final chart, say your finding in three sentences, and publish on GitHub."""),

    md("## Load your tables\n\nThe shapes must be `(101458, 10)` and `(3066, 4)`."),
    code(f'''import pandas as pd
import matplotlib.pyplot as plt

sales_clean = pd.read_csv("{WORK_DIR}sales_clean.csv")
sales_clean["invoice_date"] = pd.to_datetime(sales_clean["invoice_date"])   # a CSV forgets dates
product_value = pd.read_csv("{WORK_DIR}product_value.csv")

print(sales_clean.shape)
print(product_value.shape)'''),

    md("## Detective and polish warm-up"),
]

cells += task("predict", "Fewer or more than 5,000 rows for the Netherlands? And 671 of 3,066 products is about 1 in how many?",
              '''# My guess:
netherlands_sales = sales_clean[sales_clean["country"] == "Netherlands"]
print(netherlands_sales.shape)
print(round(3066 / 671))''')

cells += task("fill", "The Netherlands' revenue with a filter and a sum, and total revenue in millions with 1 decimal. "
              "Expected: `58182.55` and `About 1.9 million pounds`",
              '''print(round(netherlands_sales[____].____(), 2))

total_revenue = sales_clean["revenue"].sum()
millions = round(total_revenue / ____, ____)
print(f"About {millions} million pounds")''',
              '''print(round(netherlands_sales["revenue"].sum(), 2))

total_revenue = sales_clean["revenue"].sum()
millions = round(total_revenue / 1_000_000, 1)
print(f"About {millions} million pounds")''')

cells += task("fix", "Keep the class A products (`==`, not `=`), and fix the chart labels with `plt.xticks(rotation=45)` and a finding title. "
              "Expected: `(671, 4)`",
              '''class_a = product_value[product_value["abc_class"] = "A"]
print(class_a.shape)

monthly_revenue = sales_clean.groupby("month")["revenue"].sum()
plt.figure(figsize=(6, 4))
plt.bar(monthly_revenue.index, monthly_revenue.values)
plt.xlabel("Month")
plt.ylabel("Revenue (pounds)")
plt.show()''',
              '''class_a = product_value[product_value["abc_class"] == "A"]
print(class_a.shape)

monthly_revenue = sales_clean.groupby("month")["revenue"].sum()
plt.figure(figsize=(6, 4))
plt.bar(monthly_revenue.index, monthly_revenue.values)
plt.title("Revenue fell each month after December")
plt.xlabel("Month")
plt.ylabel("Revenue (pounds)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()''')

cells += task("write", "Check the same Netherlands number a second way with `groupby`, and print the UK share as a whole percent. "
              "Expected: `58182.55` and `About 85% of revenue is from the UK`",
              '''revenue_by_country = ____
print(round(revenue_by_country["Netherlands"], 2))

uk_revenue = ____
uk_share = ____
print(f"About {uk_share}% of revenue is from the UK")''',
              '''revenue_by_country = sales_clean.groupby("country")["revenue"].sum()
print(round(revenue_by_country["Netherlands"], 2))

uk_revenue = sales_clean[sales_clean["country"] == "United Kingdom"]["revenue"].sum()
uk_share = round(100 * uk_revenue / total_revenue)
print(f"About {uk_share}% of revenue is from the UK")''')

cells += task("write", "Join `abc_class` onto `sales_clean` with `merge` (count rows before and after: `101458`), then print "
              "three sentences for the ABC finding, answer first. Expected: `About 1 in 5 products bring 80% of revenue.`",
              '''classes = product_value[["stock_code", "abc_class"]]
print(len(sales_clean))
sales_with_class = ____
print(len(sales_with_class))

# Your three print lines here''',
              '''classes = product_value[["stock_code", "abc_class"]]
print(len(sales_clean))
sales_with_class = sales_clean.merge(classes, on="stock_code", how="left")
print(len(sales_with_class))

print("About 1 in 5 products bring 80% of revenue.")
print(f"Class A is {(product_value['abc_class'] == 'A').sum()} of {len(product_value)} products.")
print("Keep class A in stock first, and review the class C products.")''')

cells += [
    md("""## Project and final chart checklist

- [ ] My question is one sentence.
- [ ] I know which columns I need.
- [ ] I print the shape after each filter.
- [ ] I check one number a second way.
- [ ] My chart title says the finding, both axes have labels with units, and long labels are readable."""),

    md("""## My question

*My question:*

*The columns I need:*"""),

    md("## First analysis step"),
    blank("# Your first step\n",
          '''netherlands_products = netherlands_sales.groupby("description")["revenue"].sum()
netherlands_products = netherlands_products.sort_values(ascending=False)
netherlands_products.head(5)'''),

    md("## Check one number a second way\n\n*How I checked it:*"),
    blank("# Your check\n",
          '''lunch_box = netherlands_sales[netherlands_sales["description"] == "SPACEBOY LUNCH BOX"]
round(lunch_box["revenue"].sum(), 2)'''),

    md("## Final chart"),
    blank("# Your final chart\n",
          '''top5 = netherlands_products.head(5).sort_values()

plt.figure(figsize=(10, 4))
plt.barh(top5.index, top5.values)
plt.title("The Netherlands buys lunch boxes and snack boxes most")
plt.xlabel("Revenue (pounds)")
plt.ylabel("Product")
plt.tight_layout()
plt.show()'''),

    md("""## My three sentences

1. **Answer:**
2. **Evidence:**
3. **Recommendation:**"""),

    md("""## Publish your project on GitHub

1. In GitHub Desktop: **File > New repository** (for example `supply-chain-sales-project`).
2. Copy your notebook into that folder. In VS Code, add `README.md` with the template below.
3. In GitHub Desktop, write a short summary and click **Commit to main**.
4. Click **Publish repository**. Untick **Keep this code private**.
5. Open your link in a private window.

```
# My project title

**Question:** ...

**Data:** Chen, D. (2012). Online Retail II [Dataset]. UCI Machine Learning Repository.
https://doi.org/10.24432/C5CG6D. Licence CC BY 4.0.

**Finding:** ...

**How to run:** Download the data from the link above, put it in a folder named `data`, open the notebook in VS Code and run the cells from the top.
```"""),

    md("""## Your slides and Reflection (due before Session 6)

- **Slides (`presentation_template.pptx`):** cover, question, finding, recommendation, thank you. One chart per slide, answer in the first 30 seconds.
- **Reflection (`reflection_template.pdf`):** one page in your own words: what I can do now (show one cell), my biggest mistake and the fix, where I need help, what I would change, my next 30 days, one thing I am proud of."""),
]

SESSION = {
    "folder": "s05_project_work_charts_github",
    "cells": cells,
    "expect": ["(101458, 10)", "(3066, 4)", "5", "58182.55", "About 1.9 million pounds", "(671, 4)",
               "About 85% of revenue is from the UK", "101458\n101458",
               "About 1 in 5 products bring 80% of revenue.", "Class A is 671 of 3066 products.",
               "ROUND SNACK BOXES SET OF4 WOODLAND", "1689.6"],
}
