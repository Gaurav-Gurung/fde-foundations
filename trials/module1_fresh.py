FILE_NAME = "contacts1.txt"

def load_contacts():
    contacts = {}

    try:
        with open (FILE_NAME, "r", encoding="utf-8") as file:
            for line in file:
                content = line.strip().split(",")
                contacts[content[0]] = content[1]
    except FileNotFoundError:
        pass
    return contacts

def save_contact(contacts):
    with open (FILE_NAME, "w", encoding="utf-8") as file:
        for name, number in contacts.items():
            file.write(f"{name},{number}\n")

def add_contact(contacts):
    name = input("Enter name: ").strip().title()

    if name == "":
        print("Name cannot be blank.")
        return

    if name in contacts:
        print(f"A contact with the name {name} exists.")
        return

    number = input(f"Enter number for {name}: ").strip()

    if number == "":
        print("Number cannot be blank, contact not saved.")
        return
    
    contacts[name] = number
    save_contact(contacts)
    print(f"{name} saved to contacts.")
    
def view_contacts(contacts):

    count = 0

    if len(contacts) == 0:
        print("No contacts added yet")
    else:
        for name, number in contacts.items():
            print(f"{count + 1}. {name}: {number}")
            count += 1
            
def search_contact(contacts):
    name = input("Enter name to search: ").strip().title()

    if name == "":
        print("Name cannot be empty.")
        return

    if name not in contacts:
        print(f"No contact exists with a name of {name}.")
        return

    print(f"{name}: {contacts[name]}")


def update_contact(contacts):
    name = input("Enter name to update: ").strip().title()

    if name == "":
        print("Name cannot be empty.")
        return

    if name not in contacts:
        print(f"No contact exists with a name of {name}.")
        return

    new_number = input("Enter new number: ").strip()

    if new_number == "":
        print("Number cannot be empty, contact not saved.")
        return

    contacts[name] = new_number
    save_contact(contacts)
    print(f"{name} updated!")  

def delete_contact(contacts):
    name = input("Enter the name that you want to delete: ").strip().title()

    if name == "":
            print("Name cannot be empty.")
            return
    
    if name not in contacts:
        print(f"No contact exists with a name of {name}.")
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
        print("Please only choose from 1, 2, 3, 4, 5, or 0.")
        continue

    if choice == "1":
        add_contact(contacts)
    elif choice == "2":
        view_contacts(contacts)
    elif choice == "3":
        search_contact(contacts)
    elif choice == "4":
        update_contact(contacts)
    else:
        delete_contact(contacts)