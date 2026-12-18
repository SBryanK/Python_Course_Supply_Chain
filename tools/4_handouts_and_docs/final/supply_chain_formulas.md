# Supply chain formulas in Python

The formulas you will meet most in inventory work, each with the Python line and a worked example on our data. Finish Session 6 first: it saves `sales_clean.csv` in your `work` folder. Then make a new notebook in the folder `week_3_numpy_and_pandas/s06_cleaning_abc_charts` and run the code.

**Read this first.** Demand and spread come from the data. Lead time, service level and the two costs are **made-up inputs**: replace them with your company's numbers. The formulas also assume demand is roughly bell-shaped and the lead time is fixed. Our example product is lumpy, so treat the results as a starting point, not as an order to place.

## The example

Product 22423, REGENCY CAKESTAND 3 TIER, our top product. The shop sold something on 68 days between 1 December 2010 and 28 February 2011, so we use those 68 days (days with no sale of this product count as 0).

```python
import math
from statistics import NormalDist
import pandas as pd

sales = pd.read_csv("../../work/sales_clean.csv", parse_dates=["invoice_date"],
                    dtype={"stock_code": str})
sales["date"] = sales["invoice_date"].dt.date
trading_days = sorted(sales["date"].unique())
item = sales[sales["stock_code"] == "22423"]
daily = item.groupby("date")["quantity"].sum().reindex(trading_days, fill_value=0)

average = daily.mean()                   # 1. average daily demand
spread = daily.std()                     # 2. how much demand jumps around
lead_time = 7                            # days (assumed)
z = NormalDist().inv_cdf(0.95)           # 95% service level
safety_stock = z * spread * math.sqrt(lead_time)           # 3
reorder_point = average * lead_time + safety_stock         # 4
price = item["price"].median()
yearly_demand = average * 250            # about 250 trading days (assumed)
order_cost = 20                          # per order (assumed)
holding_cost = 0.2 * price               # 20% of the price per year (assumed)
eoq = math.sqrt(2 * yearly_demand * order_cost / holding_cost)   # 5
print(round(average, 1), round(spread, 1), round(safety_stock), round(reorder_point), round(eoq))
```

You should see `59.0 61.7 269 682 481`.

## The ten formulas

| # | Name | Formula | Result here |
|---|---|---|---|
| 1 | Average daily demand | `daily.mean()` | 59.0 units a day |
| 2 | Demand spread | `daily.std()` | 61.7 units |
| 3 | Safety stock | z x spread x square root of lead time | 269 units |
| 4 | Reorder point | average x lead time + safety stock | 682 units: order when stock falls to this |
| 5 | EOQ (order size) | square root of (2 x yearly demand x order cost / holding cost) | 481 units, from made-up costs |
| 6 | Days of supply | stock on hand / average daily demand | 8.5 days for 500 units |
| 7 | Inventory turnover | cost of goods sold / average inventory | needs inventory data, our file has none |
| 8 | XYZ class | spread / average (coefficient of variation) | 1.05: hard to predict |
| 9 | Moving average forecast | `daily.rolling(7).mean()` | 31.4 units a day on the last day |
| 10 | z for a service level | `NormalDist().inv_cdf(0.95)` | 90% is 1.28, 95% is 1.64, 99% is 2.33 |

## How to read them

- **Safety stock** is the extra you keep for the days demand is higher than average. A higher service level means a bigger z and more stock.
- **Reorder point** is the average demand while you wait for the supplier, plus the safety stock.
- **XYZ** goes with the ABC analysis from Session 6: A, B, C is how much money a product brings, X, Y, Z is how steady its demand is. A common rule of thumb is X below 0.5, Y from 0.5 to 1.0, Z above 1.0, and companies set their own limits.
- **Moving average** is the simplest forecast: tomorrow looks like the last 7 days. It lags when demand changes fast.
- Check every result against the Excel you would have made. If they disagree, trust neither until you find out why.

Data: Chen, D. (2012). Online Retail II. UCI Machine Learning Repository. https://doi.org/10.24432/C5CG6D. CC BY 4.0.
