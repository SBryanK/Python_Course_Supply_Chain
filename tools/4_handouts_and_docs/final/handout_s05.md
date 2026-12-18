# Session 5 handout: NumPy and pandas basics

Which countries outside the UK buy the most? Session 4 asked SQL; today we ask Python.

## NumPy: math on a whole list

```
import numpy as np
quantities = np.array([6, 6, 8, 6, 6, 2, 6])
prices = np.array([2.55, 3.39, 2.75, 3.39, 3.39, 7.65, 4.25])
line_values = quantities * prices      # seven answers in one line
line_values.sum()   line_values.mean()   line_values.max()
is_big = line_values > 20              # a mask: True or False for each item
line_values[is_big]                    # keep only the True items
is_big.sum()                           # True counts as 1
```

A list repeats with `* 2`. An array multiplies. Two arrays must have the same length.

## pandas: a table in Python

```
import pandas as pd
sales = pd.read_csv("../../data/online_retail_ii_lesson.csv")
sales.head()          sales.shape          sales["country"]
sales = sales.rename(columns=new_names)
sales_clean = sales.drop_duplicates()
sales_clean = sales_clean[sales_clean["quantity"] > 0]       # filter with a mask
sales_clean = sales_clean[~sales_clean["invoice"].str.startswith("C")]   # ~ means not
sales_clean = sales_clean.copy()                             # Save As
sales_clean["revenue"] = sales_clean["quantity"] * sales_clean["price"]
revenue_by_country = sales_clean.groupby("country")["revenue"].sum()
revenue_by_country.sort_values(ascending=False).head(5)
```

## The same idea in SQL (Week 2)

| pandas | SQL |
|---|---|
| table[table["price"] > 0] | WHERE price > 0 |
| groupby("country")["revenue"].sum() | GROUP BY country with SUM(revenue) |
| sort_values(ascending=False).head(5) | ORDER BY ... DESC LIMIT 5 |
| merge (Session 6) | JOIN |

## Common errors

| Last line of the error | What it means |
|---|---|
| ValueError: operands could not be broadcast | The two arrays have different lengths |
| KeyError: 'Country' | No column with that name. Check spelling and capitals |
| FileNotFoundError | The path is wrong. The notebook must sit in its session folder |
| NameError: name 'np' is not defined | Run the import cell first, from the top |
