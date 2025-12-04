from datetime import datetime
expenseList = []

def addExpenses():
    toAdd = True
    while toAdd:
        print("Adding a new expense:")
        date = input("provide date in  YYYY-MM-DD like 2024-01-24:")
        category = input("provide category:")
        amount = input("provide amount:")
        if not amount.strip().isnumeric():
            print("enter a valid amount")
            continue
        description = input("provide description:")
        
        ex = {"date": date, "category": category, "amount": amount, "description": description}
        expenseList.append(ex)
        print("Expense added successfully.")

        goAhead = input("enter Y if you want to add further Expenses:")
        if goAhead.upper() != "Y":
            toAdd = False
    print(expenseList)


def ViewExpenses():
    for expense in expenseList:
        if(validateExpense(expense)):
            print("**Expense")
            print("Date:", expense["date"])
            print("Category:", expense["category"])
            print("Amount:", expense["amount"])
            print("Description:", expense["description"])

def validateExpense(expense):
    return expense["date"] and  expense["category"] and  expense["amount"] and  expense["description"]

def set_monthly_budget():
    global monthlyBudget
    budget = input("Enter your monthly budget amount: ")
    monthlyBudget = float(budget)
    print(f"Monthly budget set to: {monthlyBudget}")
    calculate_total_expenses()

def calculate_total_expenses():   
    total = sum(float(expense["amount"]) for expense in expenseList if validateExpense(expense))
    if monthlyBudget is not None:
        if total > monthlyBudget:
            print(f"Warning: You have exceeded your monthly budget of {monthlyBudget}!")
        else:
            print(f"you have {monthlyBudget - total} left for the month.")
    return total




def add_expenses_to_csv():
    expense_csv= open("expenses.csv", "a")  # Create the file if it doesn't exist
    expense_csv.write("date,category,amount,description\n")
    
    toAdd = True    
    while toAdd:
        print("Adding a new expense:")
        date = input("provide date in  YYYY-MM-DD like 2024-01-24:")
        category = input("provide category:")
        amount = input("provide amount:")
        if not amount.strip().isnumeric():
            print("enter a valid amount")
            continue
        description = input("provide description:")
        
        ex = {"date": date, "category": category, "amount": amount, "description": description}
        expenseList.append(ex)
        expense_csv.write(f"{date},{category},{amount},{description}\n")
        print("Expense added successfully.")

        goAhead = input("enter Y if you want to add further Expenses:")
        if goAhead.upper() != "Y":
            toAdd = False
    expense_csv.close()
    print(expenseList)

def view_expenses_from_csv():
    expense_list= []
    try:
        expense_csv= open("expenses.csv", "r")
        lines = expense_csv.readlines()
        for line in lines:
            print(line.strip())
            date, category, amount, description = line.strip().split(",")
            ex = {"date": date, "category": category, "amount": amount, "description": description}
            expense_list.append(ex)
        expense_csv.close() 
    except FileNotFoundError:
        print("No expenses recorded yet.")
    return expense_list

def set_menu():
    print("Expense Tracker Menu:")
    print("1. Add Expenses")
    print("2. View Expenses")
    print("3. Track the Budget")
    print("4. Save expenses to the file")
    print("5. Save expenses and Exit")
    choice = input("Enter your choice (1-5): ")
    return choice


def main():
    choice = set_menu()
    match choice:
        case "1":
            addExpenses()
        case "2":
            ViewExpenses()
        case "3":
            set_monthly_budget()
        case "4":
            add_expenses_to_csv()
        case "5":
            add_expenses_to_csv()
            print("Exiting the program.")
            return
        case _:
            print("Invalid choice. Please select a valid option.")
    main()

main()

