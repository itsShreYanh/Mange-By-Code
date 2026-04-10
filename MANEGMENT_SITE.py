class Menu:
    def __init__(self):
        self.menu_dish1 = []
        self.menu_dish2 = []
        self.menu_dish3 = []
        self.menu_dish4 = []

    def add_dish(self, name, price, code, dish_type):
        dish = {
            "type": dish_type,
            "name": name.upper(),
            "price": price,
            "code": code,
        }
        if dish_type == 1:
            self.menu_dish1.append(dish)
        elif dish_type == 2:
            self.menu_dish2.append(dish)
        elif dish_type == 3:
            self.menu_dish3.append(dish)
        elif dish_type == 4:
            self.menu_dish4.append(dish)

    def save_DB(self, file="Database.txt"):
        with open(file, "a") as db:  # Overwrite the file to avoid duplicate entries
            for dish in self.menu_dish1:
                db.write(f"Drink\nNAME: {dish['name']}, PRISE: {dish['price']}, CODE: {dish['code']}\n")
            for dish in self.menu_dish2:
                db.write(f"Snack\nNAME: {dish['name']}, PRISE: {dish['price']}, CODE: {dish['code']}\n")
            for dish in self.menu_dish3:
                db.write(f"Sweet\nNAME: {dish['name']}, PRISE: {dish['price']}, CODE: {dish['code']}\n")
            for dish in self.menu_dish4:
                db.write(f"Meal\nNAME: {dish['name']}, PRISE: {dish['price']}, CODE: {dish['code']}\n")



if __name__ == "__main__":
 m = Menu()
 def add():
    dishN = input("Enter the Name of the Dish: ").strip()
    dishP = input("Enter the Price of the Dish: ").strip()
    dishC = input("Enter the Code of the Dish: ").strip()
    dishT = input("Enter the Type of the Dish\n(Drink, Snack, Sweet, Meal): ").strip().lower()

    if dishT == "drink":
        dishT = 1
    elif dishT == "snack":
        dishT = 2
    elif dishT == "sweet":
        dishT = 3
    elif dishT == "meal":
        dishT = 4
    else:
        print("Invalid input for dish type. Please try again.")
        return

    m.add_dish(dishN, dishP, dishC, dishT)


def pmenu(menu_type, items):
    """Prints the formatted menu for a specific category."""
    print(f"\n{menu_type}:")
    if items:
        for idx, dish in enumerate(items, 1):
            print(f"  {idx}) {dish.strip()}")
    else:
        print("  No items available.")


def view_menu():
    """Reads the menu from the file and displays categorized dishes."""
    print("\n\n\n|\t\t\t\t| MENU |\t\t\t\t|")

    # Initialize containers for each category
    menu_dish1, menu_dish2, menu_dish3, menu_dish4 = [], [], [], []

    try:
        with open("Database.txt", "r") as db:
            current_section = None
            for line in db:
                line = line.strip()
                # Assign current section based on the category heading
                if line.lower().startswith("drink"):
                    current_section = menu_dish1
                elif line.lower().startswith("snack"):
                    current_section = menu_dish2
                elif line.lower().startswith("sweet"):
                    current_section = menu_dish3
                elif line.lower().startswith("meal"):
                    current_section = menu_dish4
                elif line and current_section is not None:
                    # Add line to the respective section
                    current_section.append(line)
    except FileNotFoundError:
        print("Database file not found. Please add items to the menu first.")
        return

    # Print the categorized menus
    pmenu("DRINKS ☕", menu_dish1)
    pmenu("SNACKS 🍟", menu_dish2)
    pmenu("SWEETS 🧁", menu_dish3)
    pmenu("MEALS 🍱", menu_dish4)

def chackO():
    orders = []  # List to store orders
    try:
        with open("Database.txt", "r") as db:
            current_order = None  # Variable to store a single order
            for line in db:
                line = line.strip()

                if line.lower().startswith("order"):
                    # Start a new order when "Order" is found
                    if current_order:  # If there's an existing order, add it to the orders list
                        orders.append(current_order)
                    current_order = [line]  # Start a new order with the "Order" header
                elif line.lower().startswith("from table no.") and current_order is not None:
                    # Add the order details when we find a line starting with "From Table"
                    current_order.append(line)
                elif current_order is not None:
                    # Add additional order details if any
                    current_order.append(line)

            if current_order:
                # Add the last order if it's not already added
                orders.append(current_order)

    except FileNotFoundError:
        print("Database file not found.")
        return

    # Display the orders
    if not orders:
        print("No orders found.")
    else:
        print("\nOrders:")
        for o in orders:
            print("\n".join(o))
def orderD():
    table_no = input("Enter the table number to remove order: ").strip()
    lines_to_keep = []  # List to store all lines except the one to be removed
    
    try:
        # Read the file and filter out the lines associated with the specific table number
        with open("Database.txt", "r") as db:
            current_order = False
            for line in db:
                line = line.strip()

                # Check if the line contains the "From Table No." and matches the table number
                if line.lower().startswith(f"from table no. {table_no}"):
                    current_order = True
                    continue  # Skip this line and the subsequent lines for this order

                if current_order and line.lower().startswith("order"):
                    current_order = True
                    continue  # Skip this line and the subsequent lines for this order

                # If not part of the order to remove, add to lines_to_keep
                if not current_order:
                    lines_to_keep.append(line)

    except FileNotFoundError:
        print("Database file not found.")
        return

    # Write the remaining lines back to the file, effectively removing the order
    with open("Database.txt", "w") as db:
        for line in lines_to_keep:
            db.write(line + "\n")

    print(f"Order from Table No. {table_no} has been removed successfully.")
def remove_orders_from_file():
    try:
        # Read all lines from the file
        with open("Database.txt", "r") as file:
            lines = file.readlines()

        # Filter out lines containing the word "Order"
        lines_to_keep = [line for line in lines if "order" not in line.lower()]

        # Write back only the filtered lines
        with open("Database.txt", "w") as file:
            file.writelines(lines_to_keep)

        print("All lines containing the word 'Order' have been removed successfully.")

    except FileNotFoundError:
        print("Database file not found.")
if __name__ == "__main__":
    m = Menu()
    while True:
        print("\nMenu Options:")
        print("1) Add a Dish")
        print("2) View Menu")
        print("3) Chack Order Request")
        print("4) Order Done")
        print("5) Exit")
        print("6) Clear extra")
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add()
            m.save_DB()
        elif choice == "2":
            view_menu()

        elif choice == "3":
            chackO()
        elif choice == "4":
            orderD()

        elif choice == "5":
            print("Exiting program. Goodbye!")
            break
        elif choice == "6":
            remove_orders_from_file()
        else:
            print("Invalid choice! Please enter 1, 2, or 3.")
