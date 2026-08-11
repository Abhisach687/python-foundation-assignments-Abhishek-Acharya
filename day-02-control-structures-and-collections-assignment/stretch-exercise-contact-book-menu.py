contacts = {}

while True:
    print("\n1. Add contact")
    print("2. Search contact")
    print("3. Delete contact")
    print("4. Display all contacts")
    print("5. Exit")

    choice = input("Enter your choice: ").strip()

    # 1. Add contact
    if choice == "1":
        name = input("Enter name: ").strip().title()
        phone = input("Enter phone number: ").strip()
        email = input("Enter email: ").strip()

        contacts[name] = {
            "Phone": phone,
            "Email": email
        }

        print("Contact added successfully.")

    # 2. Search contact
    elif choice == "2":
        search_name = input("Enter name to search: ").strip().title()

        if search_name in contacts:
            print("\nContact found:")
            print("Name:", search_name)
            print("Phone:", contacts[search_name]["Phone"])
            print("Email:", contacts[search_name]["Email"])
        else:
            print("Contact not found.")

    # 3. Delete contact
    elif choice == "3":
        delete_name = input("Enter name to delete: ").strip().title()

        if delete_name in contacts:
            del contacts[delete_name]
            print("Contact deleted successfully.")
        else:
            print("Contact not found.")

    # 4. Display all contacts
    elif choice == "4":
        if not contacts:
            print("No contacts available.")
        else:
            print("\nALL CONTACTS")
            print("\n")
            for name in contacts:
                print("Name:", name)
                print("Phone:", contacts[name]["Phone"])
                print("Email:", contacts[name]["Email"])
                print("\n")
    # 5. Exit
    elif choice == "5":
        print("Exiting the contact book. Goodbye!")
        break

    else:
        print("Invalid choice. Please enter 1 to 5.")