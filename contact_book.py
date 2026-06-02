class ContactBook:
    def __init__(self):
        self.contacts = []

    def add(self, contact):
        self.contacts.append(contact)

    def remove(self, name):

        for contact in self.contacts:
            if name.lower() == contact.get_name().lower() or name.lower() in contact.get_name().lower():
                self.contacts.remove(contact)
                print(f"Contact for {name} was found and removed.")
                return

        print(f"Contact for {name} was not found.")





    def list_all(self):
        for index, contact in enumerate(self.contacts, start=1):
            print(f"{index}: {contact}")


    def search(self, query):
        matches = []

        for contact in self.contacts:
            if (query.lower() == contact.get_name().lower()
                    or query.lower() == contact.get_email().lower()
                    or query.lower() in contact.get_name().lower()
                    or query.lower() in contact.get_email().lower()):

                matches.append(contact)



        return matches
