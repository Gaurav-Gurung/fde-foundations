# stock = {"tea": 10, "samosa": 0}
# print(stock["tea"])
# print(stock.get("coffee"))
# print(stock.get("coffee", 0))
# stock["tea"] = 15
# stock["coffee"] = 5
# print(len(stock))
# del stock["samosa"]
# print(stock)
# print("samosa" in stock)
# print(stock["samosa"])

# Task A: stock report

stock = {"tea": 10, "samosa": 0, "coffee": 5, "lassi": 0}

for item, quantity in stock.items():
    if quantity > 0:
        print(f"{item}: {quantity} in stock")
    else:
        print(f"{item}: out of stock")

total_items = sum(stock.values())
print(f"Total items in stock: {total_items}")





# Task B: order bill

menu = {"tea": 20.0, "samosa": 30.0, "coffee": 50.0}
total_bill = 0.0

while True:
    user_input = input("Enter the item name or 'done' to finish: ").strip().lower()
    if user_input == "done":
        print("Thank you!")
        break
    if user_input in menu:
        print(f"Added {user_input} (Rs. {menu[user_input]:.2f})")
        total_bill += menu[user_input]
    else:
        print(f"Sorry, we don't have {user_input} on the menu.")
            
print(f"Total: Rs. {total_bill:.2f}")            