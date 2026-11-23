from nbkit import md, code, task

cells = [
    md("""# Session 1: Variables, Data Types, Lists, Dicts and If-Else

What is one order line worth, and which order lines are big? An *order line* is one product on one receipt.

Click a cell and press **Shift + Enter** to run it. Run the cells from the top."""),

    md("## Print and variables"),
    code('''print("Hello, supply chain")

product_name = "WHITE HANGING HEART T-LIGHT HOLDER"
quantity = 6
unit_price = 2.55

print(product_name)
print(quantity)'''),
]

cells += task("predict", "What does this cell print? Guess first, then run it.",
              '''# My guess:
quantity = 7
print(quantity)
quantity = 6
print(quantity)''')

cells += [
    md("## Multiply and round"),
    code('''sales_value = quantity * unit_price
print(sales_value)
print(round(sales_value, 2))'''),
]

cells += task("fill", "The WHITE METAL LANTERN costs 3.39. Its line value, rounded to 2 decimals. Expected: `20.34`",
              '''lantern_price = 3.39
lantern_value = round(quantity * ____, ____)
print(lantern_value)''',
              '''lantern_price = 3.39
lantern_value = round(quantity * lantern_price, 2)
print(lantern_value)''')

cells += [
    md("## Types and f-strings"),
    code('''print(type(quantity))
print(type(unit_price))
print(type(product_name))
print(f"We sold {quantity} units for {round(sales_value, 2)} pounds")'''),
]

cells += task("predict", "Numbers add up. What does text do? Guess both lines first.",
              '''# My guess:
print(5 + 5)
print("5" + "5")''')

cells += [
    md("## Errors\n\nRead the last line of an error first. It names the error."),
]

cells += task("fix", "A typo. Fix it so it prints `6`.",
              "print(quantiy)",
              "print(quantity)")

cells += task("fix", "Something is missing, and text is added to a number. Fix both lines so they print `hello` and `10`.",
              '''print("hello"
print("5" + 5)''',
              '''print("hello")
print(int("5") + 5)''')

cells += task("write", "CREAM CUPID HEARTS COAT HANGER: 8 units at 2.75. Save the line value in `hanger_value`. "
              "Expected: `22.0`",
              '''hanger_value = ____
print(hanger_value)''',
              '''hanger_value = round(8 * 2.75, 2)
print(hanger_value)''')

cells += task("write", "One sentence about the first line, with an f-string. Use the variables, not typed numbers. "
              "Expected: `WHITE HANGING HEART T-LIGHT HOLDER: 6 units = 15.3 pounds`",
              '''# Your f-string here
''',
              '''print(f"{product_name}: {quantity} units = {round(sales_value, 2)} pounds")''')

cells += [
    md("## Lists and counting\n\nA list holds values in order. Python counts positions from 0."),
    code('''quantities = [6, 6, 8, 6, 6, 2, 6]

print(quantities[0])
print(quantities[-1])
print(len(quantities), sum(quantities), min(quantities), max(quantities))'''),
]

cells += task("predict", "What is `quantities[2]`? And `quantities[5]`? Guess first.",
              '''# My guess:
print(quantities[2])
print(quantities[5])''')

cells += task("fill", "The average quantity is the total divided by the count. Expected: `5.71`",
              '''average_quantity = round(____(quantities) / ____(quantities), 2)
print(average_quantity)''',
              '''average_quantity = round(sum(quantities) / len(quantities), 2)
print(average_quantity)''')

cells += [
    md("## Dictionaries (a product card)"),
    code('''order_line = {
    "stock_code": "85123A",
    "description": "WHITE HANGING HEART T-LIGHT HOLDER",
    "quantity": 6,
    "price": 2.55,
    "country": "United Kingdom",
}

print(order_line["quantity"])'''),
]

cells += task("fill", "The value of this line, from the card. Expected: `15.3`",
              '''line_value = round(order_line[____] * order_line[____], 2)
print(line_value)''',
              '''line_value = round(order_line["quantity"] * order_line["price"], 2)
print(line_value)''')

cells += task("fix", "This asks for a position that does not exist, and a key spelled wrong. Fix them to print `6` and `2.55`.",
              '''print(quantities[7])
print(order_line["Price"])''',
              '''print(quantities[-1])
print(order_line["price"])''')

cells += [
    md("## Comparisons and if rules\n\nThe numbers 100 and 12 are teaching numbers, not business rules."),
    code('''quantity = order_line["quantity"]

if quantity >= 100:
    print("Big order line")
elif quantity >= 12:
    print("Medium order line")
else:
    print("Small order line")'''),
]

cells += task("predict", "Set `quantity` to 12. Which line prints? Guess first.",
              '''# My guess:
quantity = 12

if quantity >= 100:
    print("Big order line")
elif quantity >= 12:
    print("Medium order line")
else:
    print("Small order line")''')

cells += task("write", "Print `UK` if the card's country is United Kingdom, else `Outside UK`. Expected: `UK`",
              "# Your rule here\n",
              '''if order_line["country"] == "United Kingdom":
    print("UK")
else:
    print("Outside UK")''')

cells += task("write", "Add rows 8 to 10 to the list: 6, 6 and 6. Use `quantities + [...]`. Then print the new "
              "length and total. Expected: `10` and `58`",
              '''quantities = ____
print(len(quantities))
print(sum(quantities))''',
              '''quantities = quantities + [6, 6, 6]
print(len(quantities))
print(sum(quantities))''')

cells += task("case", "Invoice 536365 starts with the T-light holder (6 at 2.55), the lantern (6 at 3.39) and the coat "
              "hanger (8 at 2.75). Print their total value (`The first three lines are worth 57.64 pounds`). Then make a "
              "card for code `22752` (2 units at 7.65) and print `22752: big box` if quantity is 24 or more, else "
              "`22752: small box`. Expected: `57.64` and `22752: small box`",
              '''invoice_value = ____
print(f"The first three lines are worth {____} pounds")

babushka = {"stock_code": "22752", "quantity": 2, "price": 7.65}
# Your box rule here

# My sentence for the manager:''',
              '''invoice_value = 6 * 2.55 + 6 * 3.39 + 8 * 2.75
print(f"The first three lines are worth {round(invoice_value, 2)} pounds")

babushka = {"stock_code": "22752", "quantity": 2, "price": 7.65}
if babushka["quantity"] >= 24:
    print(f'{babushka["stock_code"]}: big box')
else:
    print(f'{babushka["stock_code"]}: small box')

# My sentence for the manager: the first three lines bring 57.64 pounds, and the babushka line needs a small box.''')

cells += [md("## Extra (homework)")]

cells += task("extra", "Change the card's country to Germany, then run your UK rule again. Expected: `Outside UK`",
              '''order_line["country"] = ____

# Your UK rule again''',
              '''order_line["country"] = "Germany"

if order_line["country"] == "United Kingdom":
    print("UK")
else:
    print("Outside UK")''')

cells += task("extra", "How many different values are in `quantities`? Use `set()` and `len`. Expected: `3`",
              '''different = ____
print(different)''',
              '''different = len(set(quantities))
print(different)''')

SESSION = {
    "folder": "s01_variables_lists_if_else",
    "cells": cells,
    "expect": ["Hello, supply chain", "15.299999999999999", "15.3", "20.34", "<class 'float'>", "55", "hello", "22.0",
               "WHITE HANGING HEART T-LIGHT HOLDER: 6 units = 15.3 pounds", "8\n2", "5.71", "2.55",
               "Small order line", "Medium order line", "UK", "10\n58",
               "The first three lines are worth 57.64 pounds", "22752: small box", "Outside UK"],
}
