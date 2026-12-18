"""Build data/online_retail_ii_lesson.db, the SQLite database for Week 2 (SQL).

The same rows as data/online_retail_ii_lesson.csv, not cleaned, split the way a real order system keeps them:
  orders       one row per invoice: invoice, invoice_date, customer_id, country
               (16 invoices have two timestamps one minute apart; the first one is kept)
  order_lines  one row per CSV row, in file order: invoice, stock_code, description, quantity, price
SQLite ships with Python, so she installs nothing.

Run from the repo root:  python tools/1_data/build_sqlite.py
"""
import sqlite3
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
CSV = ROOT / "data" / "online_retail_ii_lesson.csv"
DB = ROOT / "data" / "online_retail_ii_lesson.db"


def main():
    raw = pd.read_csv(CSV, dtype={"Invoice": str, "StockCode": str})
    raw["Customer ID"] = raw["Customer ID"].astype("Int64")

    first = raw.groupby("Invoice", sort=False).agg(
        invoice_date=("InvoiceDate", "min"), customer_id=("Customer ID", "first"), country=("Country", "first"))
    orders = first.reset_index().rename(columns={"Invoice": "invoice"})
    lines = raw[["Invoice", "StockCode", "Description", "Quantity", "Price"]].rename(columns={
        "Invoice": "invoice", "StockCode": "stock_code", "Description": "description",
        "Quantity": "quantity", "Price": "price"})

    DB.unlink(missing_ok=True)
    with sqlite3.connect(DB) as con:
        con.execute("CREATE TABLE orders (invoice TEXT PRIMARY KEY, invoice_date TEXT, customer_id INTEGER, country TEXT)")
        con.execute("CREATE TABLE order_lines (invoice TEXT, stock_code TEXT, description TEXT, quantity INTEGER, price REAL)")
        orders.to_sql("orders", con, if_exists="append", index=False)
        lines.to_sql("order_lines", con, if_exists="append", index=False)
        n_orders = con.execute("SELECT COUNT(*) FROM orders").fetchone()[0]
        n_lines = con.execute("SELECT COUNT(*) FROM order_lines").fetchone()[0]
    con.close()
    assert n_lines == len(raw) == 105335, n_lines
    assert n_orders == raw["Invoice"].nunique(), n_orders
    print(f"Wrote {DB.relative_to(ROOT)}: {n_orders} orders, {n_lines} order lines, {DB.stat().st_size / 1e6:.1f} MB")


if __name__ == "__main__":
    main()
