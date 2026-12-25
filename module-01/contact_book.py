FILE_NAME = "fresh25.txt"

def load_contacts():
    contacts = {}
    try:
        with open (FILE_NAME, "r", encoding="utf-8") as file:
            for line in file:
             parts = line.strip().split(",")
             contacts[parts[0]] = parts[1]
    except FileNotFoundError:
        pass
    return contacts


def save_contact(contacts):
    with open (FILE_NAME, "w", encoding="utf-8") as file:
        for name, number in contacts.items():
            file.write(f"{name},{number}\n") 


def add_contacts(contacts):
    name = input("Enter name: ").strip().title()

    if name == "":
        print("Name cannot be empty.")
        return

    if name in contacts:
        print(f"{name} is already saved.")
        return

    number = input(f"Enter the number for {name}: ").strip()

    if number == "":
        print("Number cannot be empty.")
        return

    contacts[name] = number
    save_contact(contacts)
    print(f"{name} saved to phonebook.")

def view_contacts(contacts):
    if len(contacts) == 0:
        print("No contacts yet.")
        return
    for name, number in contacts.items():
        print(f"{name}: {number}")

        

def search_contact(contacts):
    name = input("Enter name to search: ").strip().title()

    if name == "":
        print("Name cannot be empty.")
        return

    if name not in contacts:
        print(f"No contacts found with the name {name}.")
        return
    
    print(f"{name}: {contacts[name]}")



def update_contact(contacts):
    name = input("Enter name to update: ").strip().title()

    if name == "":
        print("Name cannot be empty.")
        return

    if name not in contacts:
        print(f"No contacts saved as {name}")
        return

    number = input(f"New number for {name}: ").strip()

    if number == "":
        print("Number cannot be empty.")
        return

    contacts[name] = number
    save_contact(contacts)
    print(f"{name} updated")

def delete_contact(contacts):
    name = input("Enter the name to delete: ").strip().title()

    if name == "":
        print("Name cannot be empty.")
        return

    if name not in contacts:
        print(f"No contact found with the name {name}.")
        return

    del contacts[name]
    save_contact(contacts)
    print(f"{name} deleted.")



contacts = load_contacts()

while True:
    choice = input("Type 1 to add, 2 to view, 3 to search, 4 to update, 5 to delete, and 0 to quit: ").strip()

    if choice == "0":
        print("Goodbye.")
        break

    if choice not in ["1", "2", "3", "4", "5"]:
        print("Select only from 1, 2, or 0.")
        continue

    if choice == "1":
        add_contacts(contacts)
    elif choice == "2":
        view_contacts(contacts)
    elif choice == "3":
        search_contact(contacts)
    elif choice == "4":
        update_contact(contacts)
    else:
        delete_contact(contacts)