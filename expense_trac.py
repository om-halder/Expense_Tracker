# Personal Expense Tracker
all_expenses = [] 

category = ["Food", "Travel", "Bills", "Entertainment", "Other"]
total_category = 5

print("Welcome")
budget_amt = int(input("Please enter your estimated budget : "))
total_spend_amt = 0

def add_expense(all_expense, budget_amt):
    global total_spend_amt
    description = input("\nDescription: ")
    spend_amt = int(input("Amount: "))
    cat = input("Category (Food/Travel/Bills/Entertainment/Other): ")

    if cat not in category:
        print(f"[INFO] '{cat}' not recognized! Categorizing under 'Other'.")
        cat = "Other"

    expense = [description, spend_amt, cat]
    total_spend_amt += spend_amt
    all_expenses.append(expense)
    print("[SUCCESS] Expense added successfully.")
    budget_warning(total_spend_amt, budget_amt)


def budget_warning(total_spend_amt, budget_amt):
    if total_spend_amt > budget_amt:
        print("\n" + "!" * 30)
        print(f"[CRITICAL BUDGET WARNING] MONTHLY LIMIT EXCEDDED!")
        print(f"  Spent: ₹{total_spend_amt} | Limit: ₹{budget_amt}")
        print(f"You are over budget by : ₹{total_spend_amt - budget_amt}")
        print("\n" + "!" * 30)


def total_expenses():
    global all_expenses, total_spend_amt
    return all_expenses, total_spend_amt

def category_breakdown():
    cat_expenses = [0] * total_category

    for row in all_expenses:    
        if row[2] == "Food":
            cat_expenses[0] += row[1]
        elif row[2] == "Travel":
            cat_expenses[1] += row[1]
        elif row[2] == "Bills":
            cat_expenses[2] += row[1]
        elif row[2] == "Entertainment":
            cat_expenses[3] += row[1]
        else:
            cat_expenses[4] += row[1]

    return cat_expenses


def view_total():
        cat_expenses = category_breakdown()
        print(f"\n----Expense Summary----")
        print(f"\nTotal Spending: ₹{total_spend_amt} / ₹{budget_amt}\n")

        #Budget warning
        if total_spend_amt > budget_amt:
            print(f"[WARNING] You have exceeded your monthly cap by ₹{total_spend_amt - budget_amt}")
        else:
            print(f"Remaining budget : ₹{budget_amt - total_spend_amt}")

        #Extreme summary
        print("\n----Extreme Summary----")
        if all_expenses:
            highest = max(all_expenses, key=lambda row:row[1])
            lowest = max(all_expenses, key=lambda row:row[1])
            print(f"Highest Expense: {highest[0]} - ₹{highest[1]} ({highest[2]})")
            print(f"Lowest Expense: {lowest[0]} - ₹{lowest[1]} ({lowest[2]})")
        else:
            print(f"Highest Expense: N/A")
            print(f"Lowest Expense: N/A")

        print("\nCategory Breakdown:")
        for i in range(len(category)):
            print(f"{category[i]}: ₹{cat_expenses[i]} ({cat_expenses[i] / total_spend_amt * 100}%)")

def filter_category():
    print("\n---Category Teardown---")
    for i, row in enumerate(category):
        print(f"{i+1}.{row}")

    option = int(input("\nChoose a category: "))
    print(f"Expenses in {category[option - 1]}")
    found = False
    for i in range(len(category)):
        
        if option == i:
            for row in all_expenses:
                if row[2] == category[option - 1]:
                    found = True
                    print(f"{row[0]} : {row[1]}")
                
    if not found:
        print("No expenses found in this category")    


user = True

while user:
    print("""
=== Personal Expense Tracker (MVP) ===

1. Add Expense
2. View All Expenses
3. View Total & Category Breakdown
4. Filter by Category
5. Change Your Budget
6. Exit
""")

    option = input("Select an option (1-6): ")

    if option == "1":
        add_expense(all_expenses, budget_amt)


    elif option == "2":
        all_expenses, total_spend_amt = total_expenses()

        print(f"Total Spending: {total_spend_amt}")
        print("History -----")
        if not all_expenses:
            print("No expenses recorded yet.")
        for row in all_expenses:
            print(f"Description: {row[0]}  Amount: {row[1]}  Category: {row[2]}")

    elif option == "3":
        view_total()

    elif option == "4":
        filter_category()

    elif option == "5":
        budget_amt = int(input(("Choose your new budget : ")))
        print("Your new budget is Updated.")

    elif option == "6":
        break

    else:
        print("\n[ERROR]Invalid Option")