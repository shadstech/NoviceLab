class Coffee:
    
    #Initialize coffee with name and price

    def __init__(self, name, price):
        self.name = name 

        self.price = price

class Order:

    #Initialize order with empty list 

    def __init__(self):
        # use a single attribute name `items` throughout
        self.items = []
    
    #Add coffee to order

    def add_item(self, coffee):
        self.items.append(coffee)
        print(f"Added {coffee.name} to your order.")

    #Calculate total price

    def total(self):
        return sum(item.price for item in self.items)
    
    #Display order Summary

    def show_order(self):

        if not self.items:
            print("No items in order.")
            return

        print("\nYour Order:")
        for i, item in enumerate(self.items, 1):
            print(f"{i}. {item.name} - ${item.price}")

        print(f"Total: ${self.total()}\n")

    
    #Handle checkout process

    def checkout(self):

        if not self.items:
            print("Your cart is empty. Add items before checkout")
            return

        self.show_order()

        confirm = input("Proceed to checkout? (yes/no): ").strip().lower()

        if confirm == 'yes':
            print("Order confirmed! Thank you for your purchase.")
            self.items.clear()
        else:
            print("Checkout cancelled.")


# Display menu and handle user input (top-level)
def main():
    menu = [
        Coffee("Espresso", 3.0),
        Coffee("Latte", 4.0),
        Coffee("Cappuccino", 4.5),
        Coffee("Mocha", 5.0)
    ]

    order = Order()

    # User interaction
    while True:
        print("\n ---- Coffee Menu ----")
        for i, coffee in enumerate(menu, 1):
            print(f"{i}. {coffee.name} - ${coffee.price}")

        print("5. View Order")
        print("6. Checkout")
        print("7. Exit")

        choice = input("Select an option: ")

        if choice in ['1', '2', '3', '4']:
            order.add_item(menu[int(choice) - 1])
        elif choice == '5':
            order.show_order()
        elif choice == '6':
            order.checkout()
        elif choice == '7':
            print("Thanks for visiting! Goodbye.")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()



