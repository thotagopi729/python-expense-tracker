from storage import save_expenses,load_expenses
from expenses import view_expenses,calculate_total,category_summary,search_expenses,update_expenses,delete_expenses

expenses = load_expenses()

#expenses.append({
   # "name": "shirt",
   # "amount": 300,
   # "category": "clothing"
#})
#view_expenses(expenses)
#total = calculate_total(expenses)
#print("Total expenses:", total)
#category_summary(expenses)
#search_expenses(expenses)
update_expenses(expenses)
#delete_expenses(expenses)