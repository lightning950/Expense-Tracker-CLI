from expense import Expense
from datetime import datetime
import matplotlib.pyplot as plt

def load_budget():
    try:
        with open("budget.txt","r") as f:
            return float(f.read())
    except:
        return None
    
def save_budget(budget):
    with open("budget.txt","w") as f:
        f.write(str(budget))
        
def main():
    expense_file_path="expense.csv" #csv=comma separated value

    budget=load_budget()
    
    if budget is None:
        budget=float(input("Set your monthly budget: ₹"))
        save_budget(budget)
        
    # pass  #do nothing,just a placeholder
    while True:
        print("\nExpense Tracker Menu")
        print("1. Add Expense")
        print("2. View Summary")
        print("3. Delete Expense")
        print("4. Category Chart")
        print("5. Monthly Spending")
        print("6. Exit")
        
        choice=input("Enter your choice: ")
        
        if choice=="1":
            expense=get_user_expense()
            save_expense_to_file(expense,expense_file_path)
        elif choice=="2":
            summarize_expenses(expense_file_path,budget)
        elif choice=="3":
            delete_expense(expense_file_path)
        elif choice=="4":
            show_chart(expense_file_path)
        elif choice=="5":
            monthly_spending(expense_file_path)
        elif choice=="6":
            print("GoodBye!")
            break
        else:
            print("Invalid Choice! Try Again")

def get_user_expense():
    print("Getting User Expense")
    expense_name=input("Enter expense name: ")
    while True:
        try:
            expense_amount=float(input("Enter expense amount: ₹"))
            break
        except ValueError:
            print("Please enter a valid number!")
    date=datetime.now().strftime("%Y-%m-%d")
    expense_categories=[
        "Food",
        "Home",
        "Work",
        "Fun",
        "Other"
    ]
    while True:
        print("Select a Category")
        for i, category_name in enumerate(expense_categories):  #print both the index and the name
            print(f"  {i+1}. {category_name}")

        value_range=f"[1-{len(expense_categories)}]"
        while True:
            try:
                selected_index = int(input(f"Enter a Category {value_range}: ")) - 1 #-1 since we added one above but to fetch that particular index need to adjust it again
                if selected_index in range(len(expense_categories)):
                    break
                else:
                    print("Invalid category number.")
            except ValueError:
                print("Please enter a valid number.") 

        if selected_index in range(len(expense_categories)):
            selected_category=expense_categories[selected_index]
            new_expense=Expense(
                name=expense_name,
                category=selected_category,
                amount=float(expense_amount),
                date=date
                )
            return new_expense
        else:
            print("Invalid category.Try again!")
         

def save_expense_to_file(expense: Expense,expense_file_path):
    print(f"Saving User Expense: {expense} to {expense_file_path}")
    with open(expense_file_path,"a", encoding="utf-8", newline="") as f: #open(filepath,"mode") a is append
        f.write(f"{expense.date},{expense.name},{expense.category},{expense.amount}\n") #encoding is used to store the emojis as well in the csv file

def summarize_expenses(expense_file_path,budget):
    print("Summarizing User Expense")
    expenses: list[Expense] = []
    try:
        with open(expense_file_path,"r",encoding="utf-8",newline="") as f:
            lines=f.readlines()
    except FileNotFoundError:
        print("No expenses found yet")
        return
    
    if not lines:
        print("No expenses to summarize")
        return
    
    for line in lines:
            date, expense_name, expense_category, expense_amount=line.strip().split(",")
            # cleaned_amount=expense_amount.replace("₹", "")
            line_expense=Expense(
                name=expense_name, 
                category=expense_category,
                amount=float(expense_amount),
                date=date
            )
            expenses.append(line_expense)
    
    amount_by_category={}
    for expense in expenses:
        key=expense.category
        if key in amount_by_category:
            amount_by_category[key]+=expense.amount
        else:
            amount_by_category[key]=expense.amount

    print("Expenses By Category:")
    for key, amount in amount_by_category.items():
        print(f"{key}: ₹{amount:.2f}")
    
    top_category=max(amount_by_category,key=amount_by_category.get)
    print(f"\nTop Spending Category: {top_category}")
    print(f"Amount: ₹{amount_by_category[top_category]:.2f}")
    total_spent=sum(expense.amount for expense in expenses)
    print(f"Total Spent: ₹{total_spent:.2f}")
    
    #-----BUDGET TRACKING---
    remaining=budget-total_spent
    if budget>0:
        percentage_used=(total_spent/budget)*100
    else:
        percentage_used=0
    
    print(f"Budget: ₹{budget:.2f}")
    print(f"Remaining: ₹{remaining:.2f}")
    print(f"Used: {percentage_used:.2f}%")
    
    if percentage_used>=90:
        print("⚠ Warning: You have used more than 90% of your budget!")
    
    #---Delete Exp
def delete_expense(expense_file_path):
    try:
        with open(expense_file_path,"r", encoding="utf-8") as f:
            lines=f.readlines()
    except FileNotFoundError:
        print("No expenses found")
        return
    if not lines:
        print("No expenses to delete")
        return
    
    print("\nExpenses:")
    for i,line in enumerate(lines):
        print(f"{i+1}. {line.strip()}")
    
    while True:
        try:
            choice=int(input("Enter no of record to delete: "))-1
            break
        except ValueError:
            print("Enter a valid number")
    if 0<=choice<len(lines):
        lines.pop(choice)
        
        with open(expense_file_path, "w", encoding="utf-8") as f:
            f.writelines(lines)

        print("Expense deleted successfully!")
    else:
        print("Invalid choice!")
        
#---matplotlib function
def show_chart(expense_file_path):
    expenses=[]
    try:
        with open(expense_file_path,"r",encoding="utf-8") as f:
            lines=f.readlines()
    except FileNotFoundError:
        print("No expenses to display")
        return
    if not lines:
        print("No expenses to display")
        return
    for line in lines:
            date,name,category,amount=line.strip().split(",")
            
            expenses.append(
                Expense(
                    name=name,
                    category=category,
                    amount=float(amount),
                    date=date
                )
            )
    amount_by_category={}
    
    for expense in expenses:
        if expense.category in amount_by_category:
            amount_by_category[expense.category]+=expense.amount
        else:
            amount_by_category[expense.category]=expense.amount
    labels=amount_by_category.keys()
    sizes=amount_by_category.values()
    
    #plot
    plt.pie(sizes,labels=labels,autopct='%1.1f%%',startangle=90) #%f=float no, 1.1=show 1 digit dec before and 1 after, %%=print actual '%'
    plt.axis('equal')
    plt.title("Expenses by Category")
    plt.show()
        
def monthly_spending(expense_file_path):
    monthly_totals = {}

    try:
        with open(expense_file_path, "r", encoding="utf-8") as f:
            lines = f.readlines()
    except FileNotFoundError:
        print("No expenses found")
        return

    if not lines:
        print("No expenses found")
        return

    for line in lines:
        date, name, category, amount = line.strip().split(",")

        month = date[:7]   # YYYY-MM
        amount = float(amount)

        if month in monthly_totals:
            monthly_totals[month] += amount
        else:
            monthly_totals[month] = amount

    print("\nMonthly Spending:")
    for month, total in monthly_totals.items():
        print(f"{month}: ₹{total:.2f}")

    months = list(monthly_totals.keys())
    totals = list(monthly_totals.values())

    plt.bar(months, totals)
    plt.title("Monthly Spending Trend")
    plt.xlabel("Month")
    plt.ylabel("Amount Spent (₹)")
    plt.show()        
if __name__=="__main__":
    main()   #run main only when this file is executed directly