# define the menu for the hotel restaurant 
menu={
    "pizza":40,
    "pasta":50,
    "burger":30,
    "salad":70,
    "coffee":80,

}

# greet 
print("Welcome to our hotel restaurant")
print("Pizza: Rs 40\nPasta: Rs 50\nBurger: Rs 30\nSalad: Rs 70\nCoffee: Rs 80")

order_total = 0

# First item
item_1 = input("Enter the item you want to order: ").lower()

if item_1 in menu:
    order_total += menu[item_1]
    print(f"Your item {item_1} has been added to your order")
else:
    print(f"Ordered item {item_1} is not available!")

# Second item
another_order = input("Do you want to add another order? (yes/no): ").lower()

if another_order == "yes":
    item_2 = input("Enter the name of the second item: ").lower()
    
    if item_2 in menu:
        order_total += menu[item_2]
        print(f"Item {item_2} has been added to your order")
    else:
        print(f"Ordered item {item_2} is not available!")

print(f"\nThe total amount to pay is Rs {order_total}")

