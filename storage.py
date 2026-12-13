import json
def save_expenses(expenses):
    with open("expenses.json","w") as file:
        json.dump(expenses,file,indent=4)
    
    print("Expenses saved successfully!")

def load_expenses():
    try:
        with open("expenses.json",'r') as file:
            saved_data= json.load(file)
            return saved_data
    except FileNotFoundError:
        print("File not found. Starting with an empty expense list.")
        return []

    except json.JSONDecodeError:
        print("Invalid or empty JSON file. Starting with an empty expense list.")
        return []
