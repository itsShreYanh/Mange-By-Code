import MANEGMENT_SITE
print("Welcome to the CENTER Cafe!")
Tno = input("Please Enter Table no.: ")
MANEGMENT_SITE.view_menu()

od = []  # List to hold the dish codes
order_details = []  # List to store the order details

while True:
    i = int(input("\nEnter 1 to ADD DISH or Enter 9 to EXIT: "))
    if i == 1:
        dc = input("ENTER DISH CODE YOU WANT TO ORDER: ")
        od.append(dc)
    elif i == 9:
        break
    else:
        print('Invalid INPUT Retry')
        continue

# Read from Database.txt and extract order details

with open("Database.txt", "r") as db:
    dish_found = False   
    for i in od:
        db.seek(0)  # Reset the file pointer to the beginning
        for line in db:
            # Check if the line contains the dish code
            if line.strip().endswith(i):
                order_details.append(line.strip())
                dish_found = True  # Mark that the dish was found
                break  # Exit the inner loop since the dish has been found
        if not dish_found:
            print(f"DISH CODE {i} NOT FOUND.")  # Display message if dish code is not found

# Initialize dishN and dishP lists outside the loop
dishN = []  # List to store dish names
dishP = []  # List to store dish prices

# Process each order and extract name and price
for orderD in order_details:
    parts = orderD.strip().replace(",", "").split(" ")
    elements_to_remove = ['NAME:', 'PRICE:', 'Rupees', 'CODE:', i]  # Elements to remove
    
    for element in elements_to_remove:
        if element in parts:  # Check if the element exists in the list
            parts.remove(element)
    
    # Now extracting the dish name and price
    if parts:
        dishN.append(parts[0])  # Dish name
        parts.pop(0)  # Remove the name from the list
    
    if parts:
        dishP.append(parts[0])  # Price
        parts.pop(0)  # Remove the price from the list

orders = [f"{name} {price} Rupees" for name, price in zip(dishN, dishP)]
print("You ordered: " + ", ".join(orders))
def requstO():
    with open("Database.txt", "a") as db:
        db.write(f"From Table no. {Tno} Dishes: {', '.join(dishN)}\n") 
requstO()
def bill():
    bil = 0
    for i in dishP:
        bil += int(i)
    print(f"Your bill is {bil}")