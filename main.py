from storage import load_expenses, save_expenses,load_expenses
from expenses import (add_expense,view_expenses,calculate_total,category_summary,search_expenses,update_expenses,delete_expenses)

def main():
    expenses=load_expenses()
    while True:
        print("/===EXPENSE TRACKER===/")
        print("1.Add expenses")
        print("2.view expenses")
        print("3.calculate total expenses")
        print("4.category-wise summary")
        print("5.search expenses")
        print("6.update expenses")
        print("7.delete expenses")
        print("8.exit")
        
        choice=int(input("Enter your Choice: "))
        
        if choice == 1:
            add_expense(expenses)
        elif choice == 2:
            view_expenses(expenses)
        elif choice == 3:
            total = calculate_total(expenses)
            print("Total Expenses: ₹{total:.2f}")
        elif choice == 4:
            category_summary(expenses)
        elif choice == 5:
            search_expenses(expenses)
        elif choice == 6:
            update_expenses(expenses)
        elif choice == 7:
            delete_expenses(expenses)
        elif choice == 8:
            print("Exiting,Thank You !:)")
            break
        
        else:
            print("Enter correct choice")

if __name__ == "__main__":
    main()
    
 

