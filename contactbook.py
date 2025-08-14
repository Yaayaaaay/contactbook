# contactbook.py
name = ["alice", "bob"]
contacts = {}

def add_contact(name, phone, email):
    if name in contacts:
        print("This contact already exists!")
    else:
        contacts[name] = {"phone": phone, "email": email}
        print(f"Added {name} to contacts.")

def update_contact(name, phone=None, email=None):
    if name in contacts:
        if phone:
            contacts[name]["phone"] = phone
        if email:
            contacts[name]["email"] = email
        print(f"Updated {name}'s contact.")
    else:
        print("Contact not found.")

def delete_contact(name):
    if name in contacts:
        del contacts[name]
        print(f"Deleted {name} from contacts.")
    else:
        print("Contact not found.")

def search_contact(query):
    found = False
    for name in contacts:
        if query.lower() in name.lower():
            print(f"{name}: {contacts[name]}")
            found = True
    if not found:
        print("No matching contacts found.")

def view_contacts():
    if contacts:
        for name, info in contacts.items():
            print(f"{name}: {info}")
    else:
        print("No contacts saved.")

# Simple menu loop
while True:
    print("\nContact Book Manager")
    print("1. Add Contact")
    print("2. Update Contact")
    print("3. Delete Contact")
    print("4. Search Contact")
    print("5. View All Contacts")
    print("6. Exit")

    choice = input("Choose an option (1-6): ")

    if choice == "1":
        name = input("Enter name: ")
        phone = input("Enter phone: ")
        email = input("Enter email: ")
        add_contact(name, phone, email)

    elif choice == "2":
        name = input("Enter name to update: ")
        phone = input("Enter new phone (or leave blank): ")
        email = input("Enter new email (or leave blank): ")
        update_contact(name, phone if phone else None, email if email else None)

    elif choice == "3":
        name = input("Enter name to delete: ")
        delete_contact(name)

    elif choice == "4":
        query = input("Enter name to search: ")
        search_contact(query)

    elif choice == "5":
        view_contacts()

    elif choice == "6":
        print("Goodbye!")
        break

    else:
        print("Invalid choice. Try again.")