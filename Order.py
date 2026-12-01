from Menu import menu


orders = []


def add_order():
    product = input("Enter product name: ")

    if product in menu:
        quantity = int(input("Enter quantity: "))

        if quantity > 0:
            order = {
                "product": product,
                "price": menu[product],
                "quantity": quantity
            }

            orders.append(order)

            print("Order added successfully!")

        else:
            print("Invalid quantity!")

    else:
        print("Product not found in menu!")


def show_orders():
    if len(orders) == 0:
        print("No orders have been registered!")

    else:
        print("\n========== Orders ==========")

        for order in orders:
            print("Product:", order["product"])
            print("Price:", order["price"])
            print("Quantity:", order["quantity"])
            print("----------------------------")
