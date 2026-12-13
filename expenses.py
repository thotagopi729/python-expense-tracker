from storage import save_expenses,load_expenses
def add_expense(expenses):
    name=input("Enter Expense Name: ")
    amount=float(input("Enter expense Amount: "))
    category=input("Enter expense category: ")
    
    my_expenses={
        "name":name,
        "amount":amount,
        "category":category
    }
    expenses.append(my_expenses)
    save_expenses(expenses)

def view_expenses(expenses):

    if not expenses:
        print("No expenses found.")
        return
    else :
        for expense in expenses:
            print(f"name: {expense['name']},\n amount: {expense['amount']}, category: {expense['category']}")
            
            
            
            
def calculate_total(expenses):
    total=0
    for item in expenses:
        total += item['amount']
    return total


def category_summary(expenses):
    category_totals={}
    
    for item in expenses:
        category=item['category']
        amount=item['amount']
        if category in category_totals:
            category_totals[category]+=amount
        else:
            category_totals[category]=amount
    for category,amount in category_totals.items():
        print(f"category: {category},\nTotal Amount: {amount}")
        
def search_expenses(expenses):
    search_name=input("Enter expenes name: ")
    found=False
    
    for item in expenses:
        if search_name.lower() == item['name'].lower():
            print("-----Expense IS-----")
            print(f"name: {item['name']},\nAmount: {item['amount']},\nCategory: {item['category']}")
            found=True
            break
    if not found:
        print("Expense not found.")

def get_valid_name():
    while True:
        name = input("Enter the new name to be updated").strip()
        if not name:
            print("Name cannot be empty.Please enter a valid name.")
            continue
        return name
    
def get_valid_category():
    while True:
        category = input("Enter a valid category to be updated!").strip()
        if not category:
            print("Category cannot be empty. Please enter a valid category.")
            continue
        return category
    

def get_valid_amount():
    while True:
        try:
            amount = float(input("Enter amount: "))

            if amount <= 0:
                print("Amount must be greater than zero.")
                continue

            return amount

        except ValueError:
            print("Please enter a valid number.")


def get_valid_choice():
    while True:
        try:
            choice = int(input("Enter Your Choice: "))

            if choice < 1 or choice > 8:
                print("Please enter a choice between 1 and 8.")
                continue

            return choice

        except ValueError:
            print("Invalid input. Please enter a number.")
 
        
def update_expenses(expenses):            
    search_name=input("Enter the Update Expense : ").strip()
    found=False
    for item in expenses:
        if search_name.lower() == item["name"].lower():
            found = True
            while True:
                    print("----Update Expenses---")
                    print("1. Update Expense Name")
                    print("2. Update Expense Amount")
                    print("3. update Expense Category")
                    print("4. Update  Both Expense Name and Amount")
                    print("5. Update Both Expense Name and Category")
                    print("6. Update Both Expense Amount and Category")
                    print("7. Update All Expense Name ,Amount and Category")
                    print("8. Exit")
                    choice=get_valid_choice()
                    if choice == 1:
                        new_name = get_valid_name()
                        item['name']=new_name
                        print("Expense name updated Successfully :)")
                        save_expenses(expenses)
                        return
                    elif choice == 2:
                        
                            new_amount=get_valid_amount()
                            item['amount']=new_amount
                            print("Expense Amount updated Successfully :)")
                            save_expenses(expenses)
                            return
                       
                    elif choice == 3:
                        new_category = get_valid_category()
                        item['category']=new_category
                        print("Expense Category updated Successfully :)")
                        save_expenses(expenses)
                        return
                       
                    elif choice == 4:
                        new_name = get_valid_name()
                       
                        
                           
                        new_amount=get_valid_amount()
                            
                        item['name']=new_name
                        item['amount']=new_amount
                        print("Expense Name and Amount are updated Successfully :)")
                        save_expenses(expenses)
                        return
                        
                    elif choice == 5:
                        new_name = get_valid_name()
                        item['name']=new_name
                        new_category = get_valid_category()
                        item['category']=new_category
                        print("Expense Name and Category are updated Successfully :)")  
                        save_expenses(expenses)
                        return
                    elif choice == 6:
                        
                            new_amount=get_valid_amount()
                            new_category = get_valid_category()
                            
                            item['category']=new_category
                            item['amount']=new_amount
                                
                            print("Expense Amount and category are updated Successfully :)")
                            save_expenses(expenses)
                            return
                        
                        
                    elif choice == 7:
                        
                            new_name = get_valid_name()
                            new_amount=get_valid_amount()
                            new_category = get_valid_category()

                            item['name']=new_name
                            item['amount']=new_amount
                            item['category']=new_category
                            print("All Expense is updated successfully")
                            save_expenses(expenses)
                            return
                        
                        
                    elif choice == 8:
                        return
                    else:
                        print("Enter correct choice")
       
    if not found:
        print("Expense not found.") 






def delete_expenses(expenses):
    search_name=input("Enter Expense to be deleted: ")
    found=False
    for item in expenses:
        if search_name.lower()==item['name'].lower():
            print("Expense Found :)..")
            expenses.remove(item)
            print("Expense deleted Successfully")
            save_expenses(expenses)
            found=True
            break
    if not found:
        print("Expense Not found")
   
   