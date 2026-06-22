
from json_handling import load_from_file, save_to_file, export_to_csv
from contact_book import ContactBook
from ui import add_contact, main_menu, remove_contact, search_for_contact


def auto_save(contact_book):
    save_to_file(contact_book.contacts)



def main():
    main_contact_book = ContactBook()
    contacts = load_from_file()
    for contact in contacts:
        main_contact_book.add(contact)

    while True:
        main_menu()
        try:
            choice = int(input("Enter your choice: "))
            if not 0 < choice < 7:
                print("choice out of bounds")
                continue
        except ValueError:
            print("Choice must be a valid integer")
            continue

        match choice:
            case 1:
                add_contact(main_contact_book)
                auto_save(main_contact_book)
            case 2:
                remove_contact(main_contact_book)
                auto_save(main_contact_book)
            case 3:
                search_for_contact(main_contact_book)
            case 4:
                main_contact_book.list_all()
            case 5:
                export_to_csv(main_contact_book.contacts)
                print("Contacts exported to contacts.csv")
            case 6:
                print("Goodbye 👋🏽")
                break

if __name__ == "__main__":
    main()




