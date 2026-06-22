from contact import Contact

def add_contact(contact_book):
    name = input("Enter contact's name: ")
    phone = input("Enter contact's phone number: ")
    email = input("Enter contact's email: ")

    try:
        contact = Contact(name, phone, email)
        contact_book.add(contact)
    except ValueError as e:
        print(e)

def remove_contact(contact_book):
    name = input("Enter the name you wish to remove: ")
    contact_book.remove(name)

def search_for_contact(contact_book):
    query = input("Enter the name/email you wish to find: ")
    matches = contact_book.search(query)
    if len(matches) > 0:
        print("Matches: ")
        for index, match in enumerate(matches, start=1):
            print(f"{index}: {match}")
    else:
        print("No matches found :/")


def main_menu():
    print("Main Menu:")
    print("1. add a contact")
    print("2. remove a contact")
    print("3. search for a contact")
    print("4. list contacts")
    print("5. export contacts to CSV")
    print("6. quit")
