class CafeManagementSystem:
    def _init_(self):
        """Initializes the Cafe Management System with a default menu and an empty cart."""
        self.menu = {
            "Coffee": 10.00,
            "Tea": 10.00,
            "Sandwich": 80.00,
            "Cake": 70.00,
            "Muffin": 50.00,
            "Smoothie": 150.00
        }
        self.cart = {}

    # ---------- Common ----------
    def show_menu(self):
        """Displays the current cafe menu with item names and prices."""
        print("\n--- Menu ---")
        if not self.menu:
            print("The menu is currently empty.")
            return
        for item, price in self.menu.items():
            print(f"{item}: ${price:.2f}")

    def search_food(self, query):
        """Searches the menu for items containing the query string (case-insensitive)."""
        print(f"\nSearch results for '{query}':")
        found = False
        query_lower = query.lower()
        for item, price in self.menu.items():
            if query_lower in item.lower():
                print(f"{item}: ${price:.2f}")
                found = True
        if not found:
            print("No matching items found.")

    # ---------- Customer Interface ----------
    def customer_interface(self):
        """Handles the interaction loop for customer actions."""
        while True:
            print("\n--- Customer Interface ---")
            print("1. View Menu")
            print("2. Search Food")
            print("3. Add to Cart")
            print("4. Remove from Cart")
            print("5. View Cart")
            print("6. Purchase from Cart")
            print("7. Readily Purchase Item")
            print("8. Exit to Main Menu")
            choice = input("Enter your choice: ")

            if choice == '1':
                self.show_menu()
            elif choice == '2':
                query = input("Enter food name to search: ")
                self.search_food(query)
            elif choice == '3':
                item = input("Enter item name to add: ")
                if item in self.menu:
                    # Removed try-except block for quantity
                    qty_str = input("Enter quantity: ")
                    qty = int(qty_str) # This will raise ValueError if input is not an integer
                    if qty <= 0:
                         print("Quantity must be positive.")
                    else:
                        self.cart[item] = self.cart.get(item, 0) + qty
                        print(f"{qty} x {item} added to cart.")
                else:
                    print(f"Sorry, '{item}' is not available on the menu.")
            elif choice == '4':
                item = input("Enter item name to remove from cart: ")
                if item in self.cart:
                    del self.cart[item]
                    print(f"'{item}' removed from cart.")
                else:
                    print(f"'{item}' not found in your cart.")
            elif choice == '5':
                self.view_cart()
            elif choice == '6':
                self.purchase_cart()
            elif choice == '7':
                item = input("Enter item to purchase: ")
                if item in self.menu:
                    # Removed try-except block for quantity
                    qty_str = input("Enter quantity: ")
                    qty = int(qty_str) # This will raise ValueError if input is not an integer
                    if qty <= 0:
                        print("Quantity must be positive.")
                    else:
                        total = self.menu[item] * qty
                        print(f"Purchased {qty} x {item} for ${total:.2f}. Thank you!")
                else:
                     print(f"Sorry, '{item}' is not available on the menu.")
            elif choice == '8':
                print("Returning to Main Menu...")
                break
            else:
                print("Invalid choice. Please try again.")

    def view_cart(self):
        """Displays the items currently in the customer's cart and the total bill."""
        if not self.cart:
            print("\nYour cart is empty.")
            return
        print("\n--- Your Cart ---")
        total = 0
        for item, qty in self.cart.items():
            cost = self.menu[item] * qty
            total += cost
            print(f"{item} x {qty} = ${cost:.2f}")
        print("-" * 20)
        print(f"Total Bill: ${total:.2f}")

    def purchase_cart(self):
        """Finalizes the purchase of items in the cart and clears the cart."""
        if not self.cart:
            print("Your cart is empty. Nothing to purchase.")
            return
        self.view_cart()
        print("\nThank you for your purchase!")
        self.cart.clear()

    # ---------- Staff Interface ----------
    def staff_interface(self):
        """Handles the interaction loop for staff actions (menu management)."""
        while True:
            print("\n--- Staff Interface ---")
            print("1. View Menu")
            print("2. Add Item to Menu")
            print("3. Remove Item from Menu")
            print("4. Edit Item Price")
            print("5. Exit to Main Menu")
            choice = input("Enter your choice: ")

            if choice == '1':
                self.show_menu()
            elif choice == '2':
                item = input("Enter new item name to add: ").strip()
                if not item:
                     print("Item name cannot be empty.")
                     continue
                if item in self.menu:
                    print(f"'{item}' already exists in the menu.")
                else:
                    # Removed try-except block for price
                    price_str = input(f"Enter price for {item}: ")
                    price = float(price_str) # This will raise ValueError if input is not a float/int
                    if price < 0:
                        print("Price cannot be negative.")
                    else:
                        self.menu[item] = price
                        print(f"'{item}' added to menu at ${price:.2f}.")
            elif choice == '3':
                item = input("Enter item name to remove: ")
                if item in self.menu:
                    del self.menu[item]
                    print(f"'{item}' removed from the menu.")
                else:
                    print(f"'{item}' not found in the menu.")
            elif choice == '4':
                item = input("Enter item name to edit price: ")
                if item in self.menu:
                    # Removed try-except block for price
                    new_price_str = input(f"Enter new price for {item}: ")
                    new_price = float(new_price_str) # This will raise ValueError if input is not a float/int
                    if new_price < 0:
                         print("Price cannot be negative.")
                    else:
                        self.menu[item] = new_price
                        print(f"Price for '{item}' updated to ${new_price:.2f}.")
                else:
                    print(f"'{item}' not found in the menu.")
            elif choice == '5':
                print("Returning to Main Menu...")
                break
            else:
                print("Invalid choice. Please try again.")

    # ---------- Main Program ----------
    def main_menu(self):
        """Displays the main menu to choose between Customer and Staff interfaces."""
        while True:
            print("\n====== Welcome to the Café Management System ======")
            print("1. Customer Interface")
            print("2. Staff Interface")
            print("3. Exit")
            choice = input("Enter your choice: ")

            if choice == '1':
                self.customer_interface()
            elif choice == '2':
                self.staff_interface()
            elif choice == '3':
                print("Goodbye! Exiting the system.")
                break
            else:
                print("Invalid option. Please try again.")


# Run the system
if _name_ == "_main_":
    system = CafeManagementSystem()
    system.main_menu()