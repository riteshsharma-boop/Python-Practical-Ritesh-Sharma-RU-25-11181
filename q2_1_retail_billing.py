# Name: <Your Name>
# Roll Number: <Your Roll Number>
# Unit: 2
# Question Number: 2.1 - Modular Retail Inventory & Billing System

import datetime
import billing_utils

inventory = {
    "P101": {"name": "Notebook", "price": 60.0, "stock": 50, "category": "Stationery"},
    "P102": {"name": "USB Drive", "price": 450.0, "stock": 20, "category": "Electronics"},
    "P103": {"name": "Coffee Mug", "price": 250.0, "stock": 15, "category": "Home"},
    "P104": {"name": "Desk Lamp", "price": 1200.0, "stock": 10, "category": "Electronics"},
    "P105": {"name": "Pen Pack", "price": 120.0, "stock": 40, "category": "Stationery"},
}

promo_categories = {"Electronics", "Books"}

def display_inventory():
    print("\n--- Store Inventory ---")
    print(f"{'Code':<6} {'Name':<15} {'Category':<12} {'Price':>8} {'Stock':>6}")
    for code, item in inventory.items():
        print(f"{code:<6} {item['name']:<15} {item['category']:<12} {item['price']:>8.2f} {item['stock']:>6}")

def main():
    cart = []
    purchased_categories = set()

    while True:
        display_inventory()
        code = input("\nEnter product code to add (or 'done' to checkout): ").strip().upper()
        if code == "DONE":
            break
        if code not in inventory:
            print("Invalid product code!")
            continue
        try:
            qty = int(input("Enter quantity: "))
            if qty <= 0 or qty > inventory[code]["stock"]:
                print("Invalid or insufficient stock!")
                continue
        except ValueError:
            print("Please enter a valid integer quantity.")
            continue

        inventory[code]["stock"] -= qty
        item = inventory[code]
        cart.append((code, item["name"], qty, item["price"], qty * item["price"]))
        purchased_categories.add(item["category"])
        print(f"Added {qty} x {item['name']} to cart.")

    if not cart:
        print("Cart is empty. Exiting.")
        return

    subtotal = sum(entry[4] for entry in cart)
    discount = billing_utils.calculate_discount(subtotal)
    taxable = subtotal - discount
    gst = billing_utils.calculate_gst(taxable)
    total = billing_utils.final_payable(subtotal, discount, gst)

    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print("\n" + "=" * 48)
    print(f"INVOICE - {timestamp}")
    print("=" * 48)
    for code, name, qty, price, line_total in cart:
        print(f"{name:<15} {qty:>3} x {price:>7.2f} = {line_total:>9.2f}")
    print("-" * 48)
    print(f"Subtotal           : Rs. {subtotal:.2f}")
    print(f"Discount           : Rs. {discount:.2f}")
    print(f"GST (18%)          : Rs. {gst:.2f}")
    print(f"Final Payable      : Rs. {total:.2f}")
    print("-" * 48)
    print(f"Purchased Categories : {purchased_categories}")
    print(f"Promo Matches        : {purchased_categories & promo_categories}")
    print("=" * 48)

if __name__ == "__main__":
    main()
