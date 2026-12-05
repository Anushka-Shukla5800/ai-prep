from models import Complaint

def large_ones(items: list[Complaint]) -> list[Complaint]:
    return [c for c in items if c.is_large()]


def main():
    complaint1 = Complaint(1, "Debit", 50000, "Transaction delayed")
    complaint2 = Complaint(2, "NEFT", 5000, "Recipient bank did not respond")
    complaint3 = Complaint(3, "Credit", 150000, "server error")
    complaint4 = Complaint(4, "UPI", 70000, "Trasactaion failed")

    print(large_ones([complaint1,complaint2,complaint3,complaint4]))

if __name__ == "__main__" : main()     
