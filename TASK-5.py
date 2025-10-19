#contact book
contacts={}
while True:
    print("1.Add contact")
    print("2.View contact")
    print("3.Search contact")
    print("4.Delete contact")
    print("5.Exit")
    choice=input("Enter your choice:")
    if choice=='1':
        name=input("Enter name: ")
        phone=input("Enter phone number: ")
        contacts[name]=phone
        print("contact added")
    elif choice=='2':
        if contacts:
            for name,phone in contacts.items():
                print(f"{name}: {phone}")
        else:
            print("no contact found")
    elif choice=='3':
        name=input("Enter name to search: ")
        if name in contacts:
            print(f"{name}: {contacts[name]}")
        else:print("Contact not found")
    elif choice=='4':
        name=input("Enter name to delete: ")
        if name in contacts:
            del contacts[name]
            print("contact deleted")
        else:
            print("contact not found")
    elif choice=='5':
        print("Your contact book is ready")
    else:
        print("Invalid choice")