# ============================================================
# Keystone Coffee Supply - Order Tracker
# Written by D. Whitaker, 2023. Last edited "a while ago".
# Note from Dana's last day: "It mostly works. Good luck!"
# ============================================================

TAX = 0.06          # PA sales tax
DISCOUNT = 0.10     # loyalty members save 10%

orders = [
    {"id": 101, "customer": "Ava Nguyen",  "item": "Coffee Beans 1lb", "qty": 3, "price": 12.50, "member": True,  "address": "12 Rose St"},
    {"id": 102, "customer": "Ben Carter",  "item": "Cold Brew Kit",    "qty": 1, "price": 34.99, "member": False, "address": "8 Hill Ave"},
    {"id": 103, "customer": "Cara Diaz",   "item": "Espresso Beans 1lb","qty": 2, "price": 15.75, "member": True,  "address": "441 Pine Rd"},
    {"id": 104, "customer": "Dan Okafor",  "item": "French Press",     "qty": 1, "price": 27.00, "member": False, "address": "9 Elm Blvd"},
]

inventory = [
    {"item": "Coffee Beans 1lb",   "stock": 42, "reorder_at": 10},
    {"item": "Cold Brew Kit",      "stock": 15, "reorder_at": 5},
    {"item": "Espresso Beans 1lb", "stock": 22, "reorder_at": 8},
    {"item": "French Press",       "stock": 3,  "reorder_at": 5},
]
def calculate_total(order):
    subtotal = order["qty"] * order["price"]

    if order["member"]:
        subtotal = subtotal - subtotal * DISCOUNT

    total = subtotal + subtotal * TAX
    return total


 def find_orders(customer):
    results = []

    for order in orders:
        if customer.lower() in order["customer"].lower():
            results.append(order)

    return results

# ---------- Daily totals ----------
grand_total = 0
for order in orders:
    total = calculate_total(order)
    grand_total = grand_total + total
    print("Order", order["id"], "-", order["customer"],
          "- $" + str(round(total, 2)))

print("Grand total: $" + str(round(grand_total, 2)))
print("Average order: $" + str(round(grand_total / len(orders), 2)))

# ---------- Receipts ----------
print()
print("--- Receipts ---")
for order in orders:
    print("Ship to:", order["customer"], ",", order["address"])

# ---------- Low stock report ----------
print()
print("--- Low Stock ---")
found = False
for i in range(len(inventory)):
    if inventory[i]["stock"] < inventory[i]["reorder_at"]:
        print("REORDER:", inventory[i]["item"], "- only", inventory[i]["stock"], "left")
        found = True
if not found:
    print("All stock levels look fine.")

# ---------- Customer search ----------
print()
print("--- Customer Search ---")

search_results = find_orders("Ava")

for order in search_results:
    print(order["customer"], "-", order["item"])