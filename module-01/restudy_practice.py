# We do: fill the blank so it prints Claude lives in Server.
# name = "Claude"
# home = "Server"
# print(____"{name} lives in {home}.")
# You do:
# 1.  Variables for your name, city and favourite food; print one sentence using all three with an f-string.
# 2.  Change the city and run again; only one line should change.
# 3.  Print your name in capitals and its length, using .upper() and len(). gaurav → GAURAV 6 (use a comma in print).
# 4.  Delete a closing quote, run, and explain the error in your own words.
# 1.9 Pro tips

# 1. Fill in the blanks

# name = "Claude"
# home = "Server"

# print(f"{name} lives in {home}")

# # 2. Variables for your name, city and favourite food; print one sentence using all three with an f-string.

# name = "Gaurav"
# city = "Chennai"
# fav_food = "Biryani"

# print(f"Hi, my name is {name}. I live in {city} and my favourite food is {fav_food}.")

# 3.  Print your name in capitals and its length, using .upper() and len(). gaurav → GAURAV 6 (use a comma in print).

# name = "gaurav"

# print(name.upper(), len(name))


# 4.  Delete a closing quote, run, and explain the error in your own words.

# name = "gaurav

# print(name)

# There is a syntax error because python doesn't know where the string ends so it is unable to print anything.

# 2.9 Practice
# We do: fill the blanks so 2 items at ₹250 print With 20% off: 400.0.
# price = ____(input("Price: "))
# qty = ____(input("Qty: "))
# print(f"With 20% off: {price * qty * ____}")
# You do:
# 1.  Room area: ask length and width in feet (decimals allowed), print the area. 125.5 and 12 → 1506.0.
# 2.  Bill split: ask the bill and number of friends; print each share rounded to 2 places, plus whole rupees and the remainder. 584745 and 99 → 5906.52, 5906.0, 51.0.
# 3.  Time: ask for a number of minutes and print hours and minutes. 200 → 3 h 20 min.
# 4.  Rounding check: predict, then run: round(7.5), round(8.5), round(8.57, 1), int(8.9). (8, 8, 8.6, 8)


# price = float(input("Price: "))
# qty = int(input("Qty: "))
# print(f"with 20% off: {price * qty * 0.8}")

# 1.  Room area: ask length and width in feet (decimals allowed), print the area. 125.5 and 12 → 1506.0.

# length = float(input("Enter the length in feet: "))
# height = float(input("Enter the height in feet: "))
# area = length * height
# print(f"area: {area:.1f}")

# 2.  Bill split: ask the bill and number of friends; print each share rounded to 2 places, 
# plus whole rupees and the remainder. 584745 and 99 → 5906.52, 5906.0, 51.0.

# bill = float(input("Enter the bill amount: "))
# total_people = int(input("Enter the number of people you want to split the bill between: "))
# print(f"Each share: {bill/total_people:.2f}, whole rupees {bill // total_people}, remainder: {bill % total_people}")

# 3.  Time: ask for a number of minutes and print hours and minutes. 200 → 3 h 20 min.

# minutes = int(input("Enter the minutes to know exactly the hours and minutes: "))
# print(f"Hours - {minutes//60} and minutes - {minutes%60}")

# # 4.  Rounding check: predict, then run: round(7.5), round(8.5), round(8.57, 1), int(8.9). (8, 8, 8.6, 8)

# 1. 8, 2. 8, 3. 8.6, 4. 8. 

# 3.8 Practice
# We do: fill the blanks so ages print Child (under 13), Teen (13–17), Adult (18–59), Senior (60+).
# age = int(input("Age: "))
# if age < 13:
#     print("Child")
# ____ age <= 17:
#     print("Teen")
# elif age ____ 59:
#     print("Adult")
# ____
#     print("Senior")
# You do:
# 1.  Temperature (°C, decimals allowed): cold below 15, pleasant 15–30, hot above 30. Test 14, 15, 30, 31.
# 2.  Marks out of 100: A (90+), B (75–89), C (50–74), Fail. Test 49, 50, 74, 75, 89, 90.
# 3.  Cinema: age and whether they have a ticket (y/n). Under 18 → "Not allowed"; 18+ with a ticket → "Enjoy"; 18+ without → "Buy a ticket first". Use a nested if.

# age = int(input("Age: "))

# if age <13:
#     print("Child")
# elif age <=17:
#     print("Teen")
# elif age <=59:
#     print("Adult")
# else:
#     print("Senior")


# 1.  Temperature (°C, decimals allowed): cold below 15, pleasant 15–30, hot above 30. Test 14, 15, 30, 31.

# temp = float(input("Enter temperature in celcius: "))

# if temp <15:
#     print("Cold")
# elif temp <=30:
#     print("Pleasant")
# else:
#     print("Hot")

# 2.  Marks out of 100: A (90+), B (75–89), C (50–74), Fail. Test 49, 50, 74, 75, 89, 90.

# marks = int(input("Enter marks: "))

# if marks >=90:
#     print("A")
# elif marks >=75:
#     print("B")
# elif marks >=50:
#     print("C")
# else:
#     print("Fail")

# 3.  Cinema: age and whether they have a ticket (y/n). Under 18 → "Not allowed"; 
# 18+ with a ticket → "Enjoy"; 18+ without → "Buy a ticket first". Use a nested if.

# age = int(input("Enter yor age: "))
# ticket = input("Type y if you have tickets or n if you don't: ").strip()


# if age >=18:
#     if ticket == "y":
#         print("Enjoy")
#     else:
#         print("Buy a ticket first")
# else:
#     print("Not allowed")

# 4.8 Practice
# We do: fill the blanks for a number adder (stop on 0). 10, 5, 25, 0 → 3 numbers, total 40.
# total = 0
# count = ____
# while True:
#     n = int(input("Number (0 to stop): "))
#     if n == 0:
#         ____
#     total += ____
#     count += ____
# print(f"{count} numbers, total {total}")
# You do:
# 1.  Expenses until 0: print how many, the total and the average. 100, 250.50, 0 → 2, 350.5, 175.25. Then run with just 0: it must not crash (hint: only divide when the count isn't 0).
# 2.  PIN lock: correct PIN "4321" (stored as text), at most 3 tries (Step 4H); "Unlocked" on a correct try, "Locked" after 3 wrong. Check: wrong, wrong, 4321 → Unlocked.
# 3.  A menu with 1 (add 1 to a counter), 2 (show the counter), 0 (quit), and a message for anything else. Use guards like Step 4G.



# total = 0
# count = 0

# while True:
#     n = int(input("Number (0 to stop): "))
#     if n == 0:
#         break
#     total += n
#     count += 1
# print(f"{count} number, total {total}")


# 1.  Expenses until 0: print how many, the total and the average. 100, 250.50, 0 → 2, 350.5, 175.25. 
# Then run with just 0: it must not crash (hint: only divide when the count isn't 0).

# count = 0
# total = 0
# average = 0

# while True:
#     n = float(input("Input number to calculate (0 to quit): "))
#     if n == 0:
#         break
#     total += n
#     count += 1
#     average = total / count
# print(f"Total {total}, count {count}, and average {average}") 

# 2.  PIN lock: correct PIN "4321" (stored as text), at most 3 tries (Step 4H); 
# "Unlocked" on a correct try, "Locked" after 3 wrong. Check: wrong, wrong, 4321 → Unlocked.

# count = 0

# while count < 3:
#     user_input = input("Enter the pin: ").strip()

#     if user_input == "4321":
#         print("Unlocked")
#         break
#     else:
#         print("Wrong Pin")
#         count += 1
#         print(f"Total tries: {count}. Tries left {3 - count}")
#         if count == 3:
#             print("Locked")

# 3.  A menu with 1 (add 1 to a counter), 2 (show the counter), 0 (quit), and a message for anything else. Use guards like Step 4G.

# counter = 0

# while True:
#     user_input = input("1 to add , 2 to show the counter, 0 to quit: ")

#     if user_input == "0":
#         print("Goodbye")
#         break

#     if user_input != "1" and user_input != "2":
#         print("Please choose from 1, 2, or 0.")
#         continue

#     if user_input == "1":
#         counter += 1
#         print("Added to the counter")
#     elif user_input == "2":
#         print(f"{counter}")


# 5.7 Practice
# We do: fill the blanks for a countdown from 10 that ends with "Lift off!".
# for n in range(____, ____, ____):
#     print(n)
# print("Lift off!")
# You do:
# 1.  Print every even number from 2 to 20 using range with a step. Then the odd numbers 1 to 19.
# 2.  Ask for a sentence; print the number of spaces and words. "I am learning Python" → 3 spaces, 4 words.
# 3.  Ask for a number and print its times table 1 to 10, then the sum of that table once at the end. 9 → 495.
    

# for i in range (10, 0, -1):
#     print(i)
# print("Lift off!")

# 1.  Print every even number from 2 to 20 using range with a step. Then the odd numbers 1 to 19.

# for i in range(2, 21, 2):
#     print(i)

# for i in range(1, 21, 2):
#     print(i)

# 2.  Ask for a sentence; print the number of spaces and words. "I am learning Python" → 3 spaces, 4 words.

# user_input = input("Type a sentence: ").strip()
# sp = 0

# for space in user_input.lower():
#     if space == " ":
#         sp += 1
# print(f"Total space: {sp}, total letter {sp + 1}")

# 3.  Ask for a number and print its times table 1 to 10, then the sum of that table once at the end. 9 → 495.

# total = 0
# user_input = int(input("Please enter a number to find its table: "))

# for i in range(1, 11):
#     print(f"{user_input} x {i} = {user_input * i}")
#     total += user_input * i
# print(total)


# def calculate_bill (months, age):
#     bill = months * 1000
#     if age >= 60:
#         print("We give a special '20%' dicount for customers 60 and above and your are eligible for it!")
#         bill = bill * 0.80
#     return bill

# count = 0
# total = 0

# while True:
#     user_input = input("Enter your name or q to quit: ").strip()

#     if user_input == "q":
#         print("Goodbye.")
#         break

#     age = int(input("Your age: "))
#     months = int(input("How long do you want to subscribe for? "))

#     if age == " " or months == " ":
#         print("Age or months cannot be empty")
#         continue


#     if age < 18:
#         print("Sorry 18+ only.")
#     else:
#         final_bill = calculate_bill(months, age)
#         print(f"{user_input} your bill is {final_bill}")
#         count += 1
#         total += final_bill

# print(f"Total Customer - {count}, and total amount colected - {total}.")
         

# 6.10 Practice
# We do (fill the blanks):
# def add_gst(amount):
#     total = amount * ____
#     return ____

# price = float(input("Price: "))
# final = add_gst(____)
# print(f"With GST: {final}")
# Expected: 750 → 885.0; 100 → 118.0.
# You do (only the patterns above):
# 1.  Like Step 6G: is_adult(age) returns True for 18 or more, else False. print(is_adult(17)) → False; print(is_adult(18)) → True.
# 2.  Like Step 6D: rectangle_area(length, width) returns the area. Ask the user for both. 12 and 10 → 120.0.
# 3.  Like Step 6I: a café loop that asks for prices until 0, uses add_gst() on each, and prints the number of items and the grand total once at the end. 100, 200, 0 → 2 items, 354.0. Keep the counter and total in the main program.



# First Section function
def gst(amount):
    total = amount * 1.18
    return total

# Second Section function

def is_adult(age):
    if age <18:
        return False
    else:
        return True


# Third Section function

def rectangle_area(length , width):
    total_area = length * width
    return total_area


# Fourth Section function

def add_gst(amount):
    """ This Program will calculate gst on the given amount"""
    total = amount * 1.18
    return total





# price = float(input("Price: "))
# final = gst(price)
# print(f"With GST: {final}")

# # 1.  Like Step 6G: is_adult(age) returns True for 18 or more, else False. print(is_adult(17)) → False; print(is_adult(18)) → True.



# result = is_adult(17)
# print(result)

# 2.  Like Step 6D: rectangle_area(length, width) returns the area. Ask the user for both. 12 and 10 → 120.0.


# length = float(input("Length: "))
# width = float(input("Width: "))

# area = rectangle_area(length, width)
# print(f"Total area {area:.2f}")

# 3.  Like Step 6I: a café loop that asks for prices until 0, uses add_gst() on each, and prints the number of items and the grand total once at the end. 
# 100, 200, 0 → 2 items, 354.0. Keep the counter and total in the main program.


# count = 0
# total = 0

# while True:
#     user_input = float(input("Enter amount or 0 to (quit): "))

#     if user_input == 0:
#         print("Goodbye.")
#         break

#     g_total = add_gst(user_input)
#     print(f"Your amount is {user_input} and after 18% GST its {g_total}.")
#     count += 1
#     total += g_total

# print(f"Total number counted are {count}, and total amount is {total}.")


# 7.7 Practice
# We do: fill the blanks so the program collects 3 marks and prints the average. 80, 90, 70 → Average: 80.0.
# marks = ____
# for _ in range(3):
#     mark = float(input("Mark: "))
#     marks.____(mark)
# print(f"Average: {sum(marks) / ____(marks)}")
# • for _ in range(3): — _ is an ordinary variable name. Programmers use it to say "I need the loop to run 3 times, but I don't use the counting number". It works exactly like for i in range(3):.
# • Careful with names: the value you .append() is the single mark (mark), not the list (marks).
# You do:
# 1.  Ask for names until done, then print how many and each name on its own line, numbered from 1. Ravi, Asha, done → 1. Ravi, 2. Asha.
# 2.  Given temps = [31, 28, 35, 30, 26], print the highest, the lowest, and how many days were above 29 (loop + counter). → 35, 26, 3.
# 3.  Extend Step 7M: add choice 4 that prints the most expensive item and its price (hint: max(prices), then prices.index(...) to find its position in items).


# marks = []

# for mark in range(3):
#     mark = float(input("Mark: "))
#     marks.append(mark)
# print(f"Average: {sum(marks)/len(marks)}")

# 1.  Ask for names until done, then print how many and each name on its own line, numbered from 1. Ravi, Asha, done → 1. Ravi, 2. Asha.

# names = []


# while True: 
#     name_input = input("Enter Name or done to quit: ").strip().title()

#     if name_input == "Done":
#         print("Goodbye.")
#         break

#     if name_input == "":
#         print("input cannot be empty.")
#         continue

#     names.append(name_input)
#     print(f"{name_input} added to the list.")

# for i in range(len(names)):
#     print(f"{i + 1}. {names[i]}")
# print(f"{len(names)} names added.")



# 2.  Given temps = [31, 28, 35, 30, 26], print the highest, the lowest, and how many days were above 29 (loop + counter). → 35, 26, 3.

# temps = [31, 28, 35, 30, 26]
# count = 0


# for i in range(len(temps)):
#     if temps[i] > 29:
#         count += 1

# print(f"{max(temps)}, {min(temps)}, and {count}")


# 3.  Extend Step 7M: add choice 4 that prints the most expensive item and its price (hint: max(prices), then prices.index(...) to find its position in items).

# def add_gst(amount):
#     """Return the amount with 18% GST added."""
#     return amount * 1.18


# items = []
# prices = []

# while True:
#     choice = input("1 add, 2 view, 3 remove, 4 most expensive, 0 checkout: ").strip()

#     if choice == "0":
#         break
#     if choice not in ["1", "2", "3", "4"]:
#         print("Please type 1, 2, 3, 4 or 0.")
#         continue

#     if choice == "1":
#         name = input("Item: ").strip()
#         price = float(input("Price: "))
#         items.append(name)
#         prices.append(price)
#     elif choice == "2":
#         if len(items) == 0:
#             print("Cart is empty.")
#         for i in range(len(items)):
#             print(f"{i + 1}. {items[i]} - ₹{prices[i]:.2f}")
#     elif choice == "3":
#         name = input("Remove which item? ").strip()
#         if name in items:
#             position = items.index(name)
#             items.pop(position)
#             prices.pop(position)
#             print(f"Removed {name}.")
#         else:
#             print(f"{name} isn't in the cart.")
#     else:
#         if len(items) == 0:
#             print("No items yet")
#             continue
#         highest = max(prices)
#         position = prices.index(highest)
#         print(f"{items[position]} - {highest:.2f}")


# subtotal = sum(prices)
# print(f"Items: {len(items)}, total with GST: ₹{add_gst(subtotal):.2f}")


# 8.7 Practice
# We do: fill the blanks so the program prints samosa costs ₹30.00.
# menu = {"tea": 20.0, "samosa": 30.0}
# item = "samosa"
# if item ____ menu:
#     print(f"{item} costs ₹{menu[____]:.2f}")
# You do:
# 1.  Marks: marks = {"Ravi": 78, "Asha": 92, "Mohan": 65}. Print each student with Pass (70+) or Fail, then the class average once at the end. → Ravi Pass, Asha Pass, Mohan Fail, average 78.33 (use :.2f).
# 2.  Price check: ask for an item name; if it's in the menu, print its price; if not, print "Not on the menu". Write one version with .get() and one with in.
# 3.  Without looking: rebuild the contact book from Step 8M, one function at a time, running after each.

# menu = {"tea": 20.0, "samosa": 30.0}
# item = "tea"

# if item in menu:
#     print(f"{item} costs Rs. {menu[item]:.2f}")


# 1.  Marks: marks = {"Ravi": 78, "Asha": 92, "Mohan": 65}. Print each student with Pass (70+) or Fail, 
# then the class average once at the end. → Ravi Pass, Asha Pass, Mohan Fail, average 78.33 (use :.2f).

# marks = {"Ravi": 78, "Asha": 92, "Mohan": 65}
# total = 0

# for name, mark in marks.items():
#     if mark >= 70:
#         print(f"{name} - {marks[name]} - Pass")
#     else:
#         print(f"{name} - {marks[name]} - Fail")
#     total += mark
# print(f"The class average is - {total/len(marks):.2f} ")

# 2.  Price check: ask for an item name; if it's in the menu, print its price; if not, print "Not on the menu". Write one version with .get() and one with in.

# menu = {"tea": 30, "samosa": 50}

# user_input = input("Enter item name: ").strip().lower()
# print(menu.get(user_input, "No such Item"))

# user_input = input("Enter item name: ").strip().lower()

# if user_input in menu:
#         print(f"{menu[user_input]}")
# else:
#         print("Not in the menu")


# 3.  Without looking: rebuild the contact book from Step 8M, one function at a time, running after each.


# def add_contacts():
#     name = input("Enter name: ").strip().title()
#     number = input("Enter phone number: ").strip()

#     if name == "" or number == "":
#         print("Name or Number cannot be empty.")
#     elif name in contacts:
#         print("A contact with similar name is already saved, contact not added.")
#     else:
#         contacts [name] = number
#         print(f"{name} added to contacts!")

# def view_contacts():
#     count = 1
#     if len(contacts) == 0:
#         print("No contacts added yet.")
#     else:
#         for name, number in contacts.items():
#             print(f"{count}. {name} - {number}")
#             count += 1

# def search_contacts():   
#     name = input("Enter the name of the contact that you want to search: ").strip().title()
#     if name not in contacts:
#         print(f"Sorry {name} not in contacts.")
#     else:
#         print(f"{name} - {contacts[name]}")

# def update_contacts():
#     name = input("Enter the name of the contact that you want to update: ").strip().title()

#     if name not in contacts:
#         print(f"No contacts named {name} has been found.")
#     else:
#         new_number = input("Enter new number: ").strip()
#         contacts[name] = new_number
#         print(f"{name}'s contact number is updated.") 

# def delete_contacts():
#     name = input("Enter the name of the contact that you want to delete. ").strip().title()

#     if name not in contacts:
#         print(f"No contacts found with {name}.")
#     else:
#         del contacts[name]
#         print(f"Contact named {name} deleted.")


# contacts = {}

# while True:
#     user_input = input("1 add, 2 view, 3 search, 4 update, 5 delete, 0 quit: ").strip()

#     if user_input == "0":
#         print("Goodbye.")
#         break

#     if user_input not in ["1", "2", "3", "4", "5"]:
#         print("Please choose between 1, 2, 3, 4, 5, or 0.")
#         continue
    
#     if user_input == "1":
#         add_contacts()
#     elif user_input == "2":
#         view_contacts()
#     elif user_input == "3":
#         search_contacts()
#     elif user_input == "4":
#         update_contacts()
#     else:
#         delete_contacts()
    

# with open ("text.txt", "w", encoding="utf-8") as file:
#     file.write("Helllo Mr. Gurung, how are you doing today?\n")
#     file.write("Hey Jarvis I'm great!\n")
# print("Saved!\n") 

# with open ("text.txt", "a", encoding="utf-8") as file:
#     file.write("Third Line\n")

# with open ("text.txt", "a", encoding="utf-8") as file:
#     file.write("Forth Line\n")

# with open ("text.txt", "r", encoding="utf-8") as file:
#     for line in file:
#         print(f"[{line.strip()}]")

# contacts = {"Gaurav": "9874563210", "Maneni": "3214569870", "Momo": "852741963", "Chow": "654789321" }


# with open ("contacts_test.txt", "w", encoding="utf-8") as file:
#     for name, phone in contacts.items():
#         file.write(f"{name}, {phone }\n")    

# with open ("contacts_test.txt", "r", encoding="utf-8") as file:
#     for line in file:
#         parts = line.strip().split(",")
#         contacts [parts[0]] = [parts[1]]
#     print(contacts) 

# marks = {"Ravi": 78, "Asha": 92}

# with open ("marks.txt", "w", encoding="utf-8") as file:
#     for name, mark in marks.items():
#         file.write(f"{name}, {mark}\n")

# loaded = {}

# with open ("marks.txt", "r", encoding="utf-8") as file:
#     for line in file:
#         parts = line.strip().split(",")
#         loaded [parts[0]] = parts[1]
# print(loaded)
# print(loaded ["Ravi"] + loaded ["Asha"])  


# 9.7 Practice
# We do: fill the blanks so the program keeps asking until a valid price is typed.
# while True:
#     ____:
#         price = float(input("Price: "))
#         ____
#     except ____:
#         print("Please type a number like 49.50")
# print(f"Price saved: {price:.2f}")
# 
# You do:
# 
# 1.  Diary: ask for a line of text and append it to diary.txt (one entry per line). 
# Run it three times, then write a second program that prints every entry numbered from 1.
# 
# 2.  Expense log: ask for amounts until 0 (use Step 9I so letters don't crash it), append each to expenses.txt, then read the file back and print the total.
# 3.  The Module 1 test: with this book closed, build Step 9M from an empty file, one function at a time, running after each.


# while True:
#     try:
#         price = float(input("Price: "))
#         break
#     except ValueError:
#         print("Please type a number like 49.50")
# print(f"Price saved: {price:.2f}")


# entry = input("Diary Input: ").strip().title()

# with open ("diary_new.txt", "a", encoding="utf-8") as file:
#     file.write(f"{entry}\n")
# print("Saved.")


# number = 0

# with open ("diary_new.txt", "r", encoding="utf-8") as file:
#     for line in file:
#         content = line
#         number += 1
#         print(f"{number}. {line}")

# 2.  Expense log: ask for amounts until 0 (use Step 9I so letters don't crash it), 
# append each to expenses.txt, then read the file back and print the total.


while True:
    try:
        user_input = float(input("Enter a amount for expense calculation or 0 to quit: "))
        if user_input == 0:
                print("Goodbye!")
                break
        with open ("expenses.txt", "a", encoding="utf-8") as file:
            file.write(f"{user_input:.2f}\n")
            print("Expenses added")
    except ValueError:
        print("Values cannot be words.")

total = 0

try:
    with open ("expenses.txt", "r", encoding="utf-8") as file:
        for line in file:
            total += float(line.strip())
except FileNotFoundError:
    print("No expenses saved yet.")
print(f"Total expense {total}")

# 3.  The Module 1 test: with this book closed, build Step 9M from an empty file, one function at a time, running after each.
