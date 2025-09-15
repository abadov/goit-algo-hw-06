from collections import UserDict
from Record import Record

class AddressBook(UserDict):
    def __init__(self):
        self.data = UserDict()

    def add_record(self, record: Record):
        self.data.update({record.name.value: record})

    def find(self, name: str):
        return self.data.get(name)

    def delete(self, name: str):
        self.data.pop(name)

    def __str__(self):
        return f"{"\n".join(str(r) for r in self.data.values())}"