# Session 6 handout: cleaning, ABC analysis and charts

Which products bring most of the money, and how do we show it?

## The cleaning log

| Step | Rows left | Code |
|---|---|---|
| Start | 105,335 | pd.read_csv(...) |
| Drop duplicates | 104,360 | drop_duplicates() |
| Remove cancelled invoices | 102,471 | ~ ...str.startswith("C") |
| Quantity above 0 | 102,257 | ["quantity"] > 0 |
| Price above 0 | 101,933 | ["price"] > 0 |
| Real products only | 101,459 | stock code starts with a digit |
| Remove the giant order | 101,458 | ["invoice"] != "541431" |

Two rules in pandas: `(rule one) & (rule two)`, with brackets. Never `and`.

## ABC analysis

```
revenue_by_product = sales_clean.groupby("stock_code")["revenue"].sum()
product_value = revenue_by_product.sort_values(ascending=False).reset_index()
product_value["cumulative_share"] = product_value["revenue"].cumsum() / total_revenue
product_value["abc_class"] = product_value["cumulative_share"].apply(abc_class)
```

A: up to 80% of revenue. B: up to 95%. C: the rest. Here 21.9% of products bring 80.0% of revenue.

## Merge: JOIN in pandas

```
product_names = sales_clean[["stock_code", "description"]].drop_duplicates(subset="stock_code")
product_value = product_value.merge(product_names, on="stock_code", how="left")
```

Check the row count before and after. 3,066 must stay 3,066.

## Charts

```
plt.figure(figsize=(10, 5))
plt.barh(top10["description"], top10["revenue"])   # plt.plot(...) for a line chart
plt.title("The top 10 products are only 9.6% of revenue")   # the title says the finding
plt.xlabel("Revenue (pounds)")
plt.tight_layout()
plt.show()
```

## Common errors

| Last line of the error | What it means |
|---|---|
| ValueError: The truth value of a Series is ambiguous | You wrote and. Use & with brackets |
| KeyError: 'Description' | The columns were renamed to lowercase |
| NameError | Run the cells from the top, in order |
