# 7. Practice
# We do: fill the blanks so the program prints samosa costs ₹30.00.
# menu = {"tea": 20.0, "samosa": 30.0}
# item = "Tea".lower()
# if item in menu:
#     print(f"{item} costs ₹{menu[item]:.2f}")
# else:
#     print("Not on the menu")


# You do:
# 1.  Marks: marks = {"Ravi": 78, "Asha": 92, "Mohan": 65}. 
# Print each student with Pass (70+) or Fail, then the class average once at the end.
#  → Ravi Pass, Asha Pass, Mohan Fail, average 78.33 (use :.2f).


# marks = {"Ravi": 78, "Asha": 92, "Mohan": 65}

# for student, score in marks.items():
#     if score >= 70:
#         print(f"{student} Pass")
#     else:
#         print(f"{student} Fail")

# total = sum(marks.values())
# average = total / len(marks)
# print(f"Average: {average:.2f}")    


# 2.  Price check: ask for an item name; if it's in the menu, print its price; if not, print "Not on the menu". 
# Use .get() in one version and in in another.


# menu = {"tea": 20.0, "samosa": 30.0}

# item = input("Enter item name: ").strip().lower()
# price = menu.get(item, 0)

# if price > 0:
#     print(f"{item} costs ₹{price:.2f}")
# else:
#     print(f"{item} is not on the menu")

# 3.  Extend the contact book (Step G) with choice 5: 
# update a phone number for an existing contact. "Ravi" not found → "Ravi not found".

contacts = {}

def update_phone_number():
    name = input("Enter the contact name to update: ").strip().title()
    if name in contacts:
        new_number = input(f"Enter the new phone number for {name}: ").strip()
        if new_number == "":
            print("Phone number cannot be empty.")
        else:
            contacts[name] = new_number
            print(f"{name}'s phone number has been updated to {new_number}.")
    else:
        print(f"{name} not found in the contact book.")


while True:
    choice = input("1 add, 2 view, 3 search, 4 delete, 5 update, 0 quit: ").strip()

    if choice == "0":
        print("Goodbye!")
        break
    if choice not in ["1", "2", "3", "4", "5"]:
        print("Please type 1, 2, 3, 4, 5 or 0.")
        continue

    if choice == "1":
        name = input("Name: ").strip().title()
        phone = input("Phone: ").strip()
        if name == "" or phone == "":
            print("Name and phone can't be empty.")
        elif name in contacts:
            print(f"{name} already exists.")
        else:
            contacts[name] = phone
            print(f"{name} added.")
    elif choice == "2":
        if len(contacts) == 0:
            print("No contacts yet.")
        for name, phone in contacts.items():
            print(f"{name}: {phone}")
    elif choice == "3":
        name = input("Search name: ").strip().title()
        if name in contacts:
            print(f"{name}: {contacts[name]}")
        else:
            print(f"{name} not found.")
    elif choice == "5":
        update_phone_number()   
    else:
        name = input("Delete name: ").strip().title()
        if name in contacts:
            del contacts[name]
            print(f"{name} deleted.")
        else:
            print(f"{name} not found.")