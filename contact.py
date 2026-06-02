class Contact:

    def __init__(self, name, phone, email):
        if not name.strip():
            raise ValueError("Name cannot be empty")

        self.name = name
        self.phone = phone
        self.email = email

    def __str__(self):
        return f"{self.name} | {self.phone} | {self.email}"
