from Name import Name
from Phone import Phone

class Record:
    def __init__(self, name):
        self.name = Name(name)
        self.phones = dict()

    def add_phone(self, phone_number: str):
        phone = Phone(phone_number)
        self.phones.update({phone.value: phone})

    def remove_phone(self, phone_number: str):
        phone = Phone(phone_number)
        self.phones.pop(phone.value)

    def edit_phone(self, phone_number: str, new_phone_number: str):
        self.remove_phone(phone_number)
        self.add_phone(new_phone_number)

    def find_phone(self, phone_number: str):
        return self.phones.get(phone_number)

    def __str__(self):
        return f"Contact name: {self.name.value}, " f"Phone numbers: {"; ".join(self.phones.keys())}"