expenses=[]

def addExpense():
    name=input("Item name: ")
    amt=float(input("Amount: "))
    category=input("Category: ")
    expenses.append([name,amt,category])
    print("Added!")

def showExpenses():
    if(len(expenses)==0):
        print("No expenses found.")
        return
    print("\nAll Expenses:")
    for e in expenses:
        print(e[0],"-",e[1],"-",e[2])

def showTotal():
    total=0
    for e in expenses:
        total+=e[1]
    print("Total spent:",total)

def showByCategory():
    cat=input("Enter category: ")
    found=False
    for e in expenses:
        if(e[2].lower()==cat.lower()):
            print(e[0],"-",e[1])
            found=True
    if(not found):
        print("No expenses in this category.")

def main():
    while(True):
        print("\n1.Add Expense")
        print("2.Show All Expenses")
        print("3.Show Total")
        print("4.Show by Category")
        print("0.Exit")
        c=input("Choice: ")

        if(c=="1"):
            addExpense()
        elif(c=="2"):
            showExpenses()
        elif(c=="3"):
            showTotal()
        elif(c=="4"):
            showByCategory()
        elif(c=="0"):
            print("Goodbye!")
            break
        else:
            print("Invalid!")

main()
