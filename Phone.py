import re
from Field import Field

class PhoneTooShortError(Exception):
    pass

class Phone(Field):
	def __init__(self, value):
		if re.search(r"^\d{10,}$", value):
			super().__init__(value)
		else:
			raise PhoneTooShortError("Phone number has to be 10 digits or more")
