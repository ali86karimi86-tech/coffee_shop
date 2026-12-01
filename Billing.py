from Order import orders


def calculate_total():
    total = 0

    for order in orders:
        total += order["price"] * order["quantity"]

    return total


def calculate_discount(total):
    if total > 1000000:
        discount = total * 0.10
    else:
        discount = 0

    return discount


def print_invoice():
    print("\n========== Invoice ==========")

    if len(orders) == 0:
        print("No orders have been registered!")
        return

    for order in orders:
        print("Product:", order["product"])
        print("Quantity:", order["quantity"])

    total = calculate_total()
    discount = calculate_discount(total)
    final_amount = total - discount

    print("----------------------------")
    print("Total:", total, "Toman")
    print("Discount:", discount, "Toman")
    print("Final Amount:", final_amount, "Toman")
    print("============================")
