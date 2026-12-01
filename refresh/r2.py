import json 

def read_complaints(path):
    try:
        with open(file=path,mode='r',encoding='utf-8') as file:
            list = json.load(file)
    except FileNotFoundError:
        print("File Not Found at the specified location")
        return []
    except json.JSONDecodeError as e:
        print(f"There is an issue in the json file. please review {e}")
        return []
    return list

print(read_complaints("refresh/complaints.json"))
read_complaints("transactions.json")
read_complaints("refresh/complaints1.json")