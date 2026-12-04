# # def add_gst (amount):
# #     return amount * 1.18

# # # # 7. Practice fill in the blanks

# # marks = []

# # for mark in range(3):
# #     mark = float(input("Mark: "))
# #     marks.append(mark)
# # print(f"Average: {sum(marks) / len(marks)}")

# # # # 1.  Ask for names until done, then print how many and each name on its own line, 
# # # # numbered from 1. Ravi, Asha, done → 1. Ravi, 2. Asha.

# # total_names = []
# # while True:
# #     user_input = input("Please enter names or q to quit: ")
# #     if user_input == "q":
# #         print("Goodbye!")
# #         break 
# #     total_names.append(user_input) 
# #     print(f"{total_names} added.")
# # for i in range(len(total_names)):
# #     print(f"{i+1}. {total_names[i]}")


# # # # 2.  Given temps = [31, 28, 35, 30, 26], print the highest, the lowest, and how many days were above 29 (loop + counter). → 35, 26, 3.


# # temps = [31, 28, 35, 30, 26]

# # print(max(temps))
# # print(min(temps))

# # hot_days = 0
# # for temp in temps:
# #     if temp > 29:
# #         hot_days += 1
# # print(f"Days above 29: {hot_days}") 



# # # 3.  Extend Step G: add choice 4 that prints the most expensive item and its price (hint: max(prices) 
# # # then prices.index(...) to find its position in items).

# # items = []
# # prices = []

# # while True: 
# #     choice = input("1 add, 2 view, 3 remove, 4 most expensive, 0 checkout: ").strip()

# #     if choice == "0":
# #         break
# #     if choice not in ["1", "2", "3", "4"]:
# #         print("Please type 1, 2, 3, 4, or 0.")
# #         continue

# #     if choice == "1":
# #         name = input("Item: ").strip()
# #         price = float(input("Price: "))
# #         items.append(name)
# #         prices.append(price)
# #     elif choice == "2":
# #         if len(items) == 0:
# #             print("Cart is empty.")
# #         for i in range(len(items)):
# #             print(f"{i + 1}. {items[i]} - Rs. {prices[i]:.2f}")
# #     elif choice == "4":
# #         if len(items) == 0:
# #             print("Caret is empty.")
# #             continue
# #         max_price = max(prices)
# #         position = prices.index(max_price)
# #         print(f"Most Expensive: {items[position]} - Rs. {max_price:.2f}")
# #     else:
# #         name = input("Remove which item? ").strip()
# #         if name in items:
# #             position = items.index(name)
# #             items.pop(position)
# #             prices.pop(position)
# #             print(f"Removed {name}.")
# #         else:
# #             print(f"{name} isin't in the cart.")

# # subtotal = sum(prices)
# # print(f"Items: {len(items)}, total with GST: Rs. {add_gst(subtotal):.2f}")


# # 1.
# print(round(554.2525))
# print(f"{554.2525:.2f}")

# # 2.
# cart = ["tea", "samosa"]

# user_input = input("Enter the item name you want to add: ")
# print(f"{cart[[0]]}")
# print(f"{cart[[2]]}")
# new_item = cart.append(user_input)
# total = len(cart)
# print(total)

# # 3.
# # No idea

# # 4.
# # It's like if statement like "tea" in cart will mean check if its there and not in cart then check that it should not be there. It Check and then if its there then true and if not then false.

# # 5.
# # with the chain only one block will run and with seperate ifs three will run.


# ---------------- New Task ----------------  

# Task 1: fix the names program from yesterday

# Ask for names until the user types done. Use .strip().
# After each name, print only that name with "added", like Ravi added.
# After the loop, print how many names there are, then each name numbered from 1.

# Expected for Ravi, Asha, done:

# Ravi added.
# Asha added.
# 2 names:
# 1. Ravi
# 2. Asha

# names = []

# while True:
#     user_input = input("Enter Name or type done to quit: ").strip()

#     if user_input == "done":
#         break
#     names.append(user_input)
#     print(f"{user_input} added.")

# print(f"{len(names)} names:")
# for i in range(len(names)):
#     print(f"{i +1}. {names[i]}")







# Task 2: in / not in

# python
# menu = ["tea", "coffee", "samosa", "vada pav"]
# Ask the user what they want to order.
# If it's in the menu, print Coming right up: <item>.
# If it's not in the menu, print Sorry, we don't have <item>.

# Test samosa → Coming right up: samosa. Test pizza → Sorry, we don't have pizza.


menu = ["tea", "coffee", "samosa", "vada pav"]

while True:
    user_input = input("1 to see our menu, 2 to order, 0 to quit: ").strip().lower()

    if user_input == "0":
        print("See you again!")
        break
    
    if user_input == "1":
        for i in range(len(menu)):
            print(f"{i + 1}. {menu[i]}")    
    elif user_input == "2":
        order = input("What would you like to order? ").strip()
        if order in menu:
            print(f"Coming right up: {order}.")
        else:
            print(f"Sorry we don't have {order}.")
    else:
        print("Please choose from 1, 2, or 0.")





# Task 3: one position, two lists (Step F2.3)

# python
# students = ["Ravi", "Asha", "Mohan"]
# marks = [78, 92, 65]

# Using for i in range(len(students)):, print each student with their mark and "Pass" or "Fail" (pass is 70 or more):

# 1. Ravi - 78 - Pass
# 2. Asha - 92 - Pass
# 3. Mohan - 65 - Fail


# students = ["Ravi", "Asha", "Mohan"]
# marks = [78, 92, 65]

# for i in range(len(students)):
#     if marks[i] >= 70:
#         result = "Pass"
#     else:
#         result = "Fail"
#     print(f"{i+1}. {students[i]} - {marks[i]} - {result}")