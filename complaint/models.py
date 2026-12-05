from dataclasses import dataclass

@dataclass
class Complaint:
    id: int
    category: str
    amount: float
    text: str

    def is_large(self) -> bool:
        return self.amount >= 50_000


