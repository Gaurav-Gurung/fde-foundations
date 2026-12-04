# FILE_NAME = "contacts.txt"

# def load_contacts():
#     contacts = {}
#     try:
#         with open (FILE_NAME, "r", encoding="utf-8") as file:
#             for line in file:
#                 parts = line.strip().split(", ")
#                 if len(parts) == 2:
#                     contacts[parts[0]] = parts[1]
#     except FileNotFoundError:
#         pass
#     return contacts

# def save_contacts(contacts):
#     with open(FILE_NAME, "w", encoding="utf-8") as file:
#         for name, phone in contacts.items():
#             file.write(f"{name}, {phone}\n")

# contacts = load_contacts()
# print(f"Loaded {len(contacts)} contacts.")

# while True:
#     choice = input("1 add, 2 view, 3 delete, 0 quit: ").strip()
#     if choice == "0":
#         print("Goodbye!")
#         break
#     if choice not in ["1", "2", "3"]:
#         print("Please enter 1, 2, 3, or 0.")
#         continue
#     if choice == "1":
#         name = input("Enter name: ").strip()
#         phone = input("Enter phone: ").strip()
#         if name == "" or phone =="":
#             print("Name and phone cannot be empty.")
#         else:
#             contacts[name] = phone
#             save_contacts(contacts)
#             print(f"{name} saved.")
#     elif choice == "2":
#         if len(contacts) == 0:
#             print("No contacts yet.")
#         else:
#             for name, phone in contacts.items():
#                 print(f"{name}: {phone}")
#     else:
#         name = input("Enter the name to delete: ").strip().title()
#         if name in contacts:
#             del contacts[name]
#             save_contacts(contacts)
#             print(f"{name} deleted.")
#         else:
#             print(f"{name} not found.") 



# with open("notes.txt", "w", encoding="utf-8") as file:
#     file.write("Hello from python\n")
#     file.write("Second line\n")
# print("Saved")

# with open("notes.txt", "a", encoding="utf-8") as file:
#     file.write("Third line\n")
    

# # with open("notes.txt", "r", encoding="utf-8") as file:
# #     content = file.read()
# #     print(content)

# with open("notes.txt", "r", encoding="utf-8") as file:
#     for line in file:
#         print(f"[{line.strip()}]")

# line = "Ravi, 980215478"
# parts = line.split(", ")
# print(parts)
# print(parts[0])
# print(parts[1])

# contacts = {"Ravi": "980215478", "John": "980215479", "Smith": "980215480"}

# with open("contacts.txt", "w", encoding="utf-8") as file:
#     for name, phone in contacts.items():
#         file.write(f"{name}, {phone}\n")

# with open("contacts.txt", "r", encoding="utf-8") as file:
#     for line in file:
#         parts = line.strip().split(", ")
#         contacts[parts[0]] = parts[1]
#     print(contacts)


# age = int(input("Enter your age: "))

# try:
#     age = int(input("Enter your age: "))
#     print(f" Next year your age will be {age + 1}")
# except ValueError:
#     print("Please type a whole number.")
# print("Program continues.")


# while True:
#     try:
#         age = int(input("Enter your age: "))
#         break
#     except ValueError:
#         print("Please type a whole number.")
# print(f"Age saved: {age}")


# contact = {}


# try:
#     with open("contact.txt", "r", encoding="utf-8") as file:
#         for line in file:
#             parts = line.strip().split(", ")
#             contact[parts[0]] = parts[1]
# except FileNotFoundError:
#     print("No saved contacts yet - starting fresh.")
# print(contact)




# ---------- Practice ----------

# We do: fill the blanks so the program keeps asking until a valid price is typed.

# while True:
#     try:
#         price = float(input("Price: "))
#         break
#     except ValueError:
#         print("Please type a number like 49.50")
# print(f"Price saved: {price:.2f}")


# You do:
# 1.  Diary: ask for a line of text and append it to diary.txt (one entry per line). 
# Run it three times, then write a second program that prints every entry numbered from 1.

# FILE_NAME = "diary.txt"

# while True:
#     try:
#         entry = input("Write your diary entry or 0 to quit: ")
#         if entry == "0":
#             print("Goodbye!")
#             break
#         with open("diary.txt", "a", encoding="utf-8") as file:
#             file.write(entry + "\n")
#     except ValueError:
#         print("Please type a valid entry.")

# try:
#     with open("diary.txt", "r", encoding="utf-8") as file:
#         print("Your diary entries:")
#         for i, line in enumerate(file, start=1):
#             print(f"{i}. {line.strip()}")
# except FileNotFoundError:
#     print("No diary entries found.")




# 2.  Safe calculator: ask for two numbers and divide the first by the second. 
# Catch ValueError (not a number) and ZeroDivisionError (dividing by 0) with two separate except blocks, 
# each with its own message.

try:
    num1 = float(input("Enter a number: "))
    num2 = float(input("Enter another number: "))
    result = num1 / num2
    print(f"{result:.2f}")
except ValueError:
    print("Please type a valid number.")
except ZeroDivisionError:
    print("Please enter a non-zero number for the second value.")





# 3.  Extend Step I: add the search (3) and update (5) choices from your Chapter 8 contact book, saving after the update.

# FILE_NAME = "contacts.txt"

# def new_contact(contacts, name, phone):
#     contacts[name] = phone
#     save_contacts(contacts)
#     print(f"{name} saved.")

# def load_contacts():
#     contacts = {}
#     try:
#         with open (FILE_NAME, "r", encoding="utf-8") as file:
#             for line in file:
#                 parts = line.strip().split(", ")
#                 if len(parts) == 2:
#                     contacts[parts[0]] = parts[1]
#     except FileNotFoundError:
#         pass
#     return contacts

# def search_contact(contacts, name):
#     return contacts.get(name)


# def update_contact(contacts, name, new_phone):
#     if name in contacts:
#         contacts[name] = new_phone
#         save_contacts(contacts)
#         return True
#     return False

# def save_contacts(contacts):
#     with open(FILE_NAME, "w", encoding="utf-8") as file:
#         for name, phone in contacts.items():
#             file.write(f"{name}, {phone}\n")

# contacts = load_contacts()
# print(f"Loaded {len(contacts)} contacts.")




# while True:
#     choice = input("1 add, 2 view, 3 delete, 4 search, 5 update, 0 quit: ").strip()
#     if choice == "0":
#         print("Goodbye!")
#         break
#     if choice not in ["1", "2", "3", "4", "5"]:
#         print("Please enter 1, 2, 3, 4, 5, or 0.")
#         continue
#     if choice == "1":
#         new_contact(contacts, input("Enter name: ").strip().title(), 
#         input("Enter phone: ").strip())
#         if name == "" or phone =="":
#             print("Name and phone cannot be empty.")
#         else:
#             contacts[name] = phone
#             save_contacts(contacts)
#             print(f"{name} saved.")
#     elif choice == "2":
#         if len(contacts) == 0:
#             print("No contacts yet.")
#         else:
#             for name, phone in contacts.items():
#                 print(f"{name}: {phone}")
#     elif choice == "3":
#         name = input("Enter the name to delete: ").strip().title()
#         if name in contacts:
#             del contacts[name]
#             save_contacts(contacts)
#             print(f"{name} deleted.")
#         else:
#             print(f"{name} not found.")
#     elif choice == "4":
#         name = input("Enter the name to search: ").strip().title()
#         phone = search_contact(contacts, name)
#         if phone:
#             print(f"{name}: {phone}")
#         else:
#             print(f"{name} not found.")
#     elif choice == "5":
#         name = input("Enter the name to update: ").strip().title()
#         new_phone = input("Enter the new phone number: ").strip()
#         if update_contact(contacts, name, new_phone):
#             print(f"{name}'s phone number updated.")
#         else:
#             print(f"{name} not found.") 