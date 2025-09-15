from dataclasses import dataclass, field


@dataclass
class Field:
    value: str
    def __str__(self):
        return str(self.value)
