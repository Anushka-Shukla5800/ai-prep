from dataclasses import dataclass

@dataclass
class Complaint:
    id: int
    category: str
    amount: float
    text: str

    def is_large(self) -> bool:
        if(self.amount>=50000):
            return True
        return False
    
def large_ones(items: list[Complaint]) -> list[Complaint]:
    largeItems = []
    for item in items:
        if(item.is_large()):
            largeItems.append(item)
    return largeItems


complaint1 = Complaint(1,"Debit",50000,"Trasactaion delayed")
complaint2 = Complaint(2,"NFT",5000,"Reciepient bank did not respond")
complaint3 = Complaint(3,"Credit",150000,"server error")
complaint4 = Complaint(4,"UPI",70000,"Trasactaion failed")

print(large_ones([complaint1,complaint2,complaint3,complaint4]))
