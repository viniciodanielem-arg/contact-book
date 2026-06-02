class Contact:

    def __init__(self, name, phone, email):
        if not name.strip():
            raise ValueError("Name cannot be empty")

        self.name = name
        self.phone = phone
        self.email = email

    def __str__(self):
        return f"{self.name} | {self.phone} | {self.email}"

    def get_name(self):
        return self.name

    def get_email(self):
        return self.email

    def get_phone_number(self):
        return self.phone
