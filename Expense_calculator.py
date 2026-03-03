exp=[]
def add_expense():
    name=input("Enter expense name")
    amount=float(input("Enter the amount"))
    expense={"name":name, "amount":amount}
    exp.append(expense)
    print("Expense Added Successfully!")
    print("Total Expenses",cal())
def view_expenses():
    if not exp:
        print("No expenses added")
        return
    else:
        for index,expense in enumerate(exp,start=1):
            print(f"{index}. {expense['name']} - {expense['amount']}")
def cal():
    total=sum(expense["amount"] for expense in exp)
    return total
def del_exp():
    view_expenses()
    if not exp:
        return
    try:
        choice=int(input("enter the expense number to be delete:"))
        if 1<=choice and choice <=len(exp):
            remove=exp.pop(choice-1)
            print(f"{remove['name']} deleted successfully")
            print("Updated Total:",cal())
        else:
            print("Invalid choice")
    except ValueError:
        print("please enter a valid number")
def menu():
    while(True):
        print("\n==== Expense Tracker====")
        print("1.Add Expense")
        print("2.View Expense")
        print("3.Calculate Expense")
        print("4.Delete Expense")
        print("5.Exit")
        choice=int(input("Choose an option"))
        if choice==1:
            add_expense()
        elif choice==2:
            view_expenses()
        elif choice==3:
            print("Total spending",cal())
        elif choice==4:
            del_exp()
        elif choice==5:
            print("Exiting Thank you!")
            break
        else:
            print("Invalid option . Try Again")
menu()


