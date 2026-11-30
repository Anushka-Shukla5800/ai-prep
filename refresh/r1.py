import json 

complaints = [
    {"id":1,"category":"Debit","Amount":50000},
    {"id":2,"category":"Credit","Amount":34000},
    {"id":3,"category":"NFT","Amount":150000},
    {"id":4,"category":"Debit","Amount":90000}
]



def total_for(complaints: json, category: str) -> int :
    sum=0
    for complaint in complaints:
        if(complaint['category']==category):
            sum+=complaint['Amount']
    return sum

def save(complaints,path):
    with open(file=path,mode='w',encoding='utf-8') as file:
        json.dump(complaints,file)
    
def load(path):
    with open(file=path,mode='r',encoding='Utf-8') as file:
        complaints = json.load(file)

print(total_for(complaints,"Debit"))

save(complaints,"refresh/complaints1.json")
load("refresh/complaints1.json")



