import json
import csv
from contact import Contact
FILE_PATH = "contacts.json"

def load_from_file():

    contacts = []

    try:
        with open(FILE_PATH, "r") as file:
            data = json.load(file)
            for person in data:
                contacts.append(
                    Contact(person["name"],
                            person["phone"],
                            person["email"]))

    except FileNotFoundError:
        pass

    return contacts


def save_to_file(contacts):

    contact_dicts = []

    for contact in contacts:
        contact_dicts.append({
            "name": contact.name,
            "phone": contact.phone,
            "email": contact.email}
        )

    with open(FILE_PATH, "w") as file:
        json.dump(contact_dicts, file, indent=4)


def export_to_csv(contacts, filename="contacts.csv"):
    with open(filename, "w", newline="") as file:
        writer = csv.writer(file)

        writer.writerow(["name", "phone", "email"])

        for contact in contacts:
            writer.writerow([
                contact.get_name(),
                contact.get_phone_number(),
                contact.get_email()
            ])

