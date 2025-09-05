# Personal Expense Tracker 

# Step 1: Dictionary to store expenses
expenses = {}

# Run the menu continuously until the user chooses to exit
while True:
    # Display Menu
    print("***PERSONAL EXPENSE TRACKER***")
    print("1. Add Expense")
    print("2. View Total Spent")
    print("3. View Per-Category Breakdown")
    print("4. Exit")

    # Step 3: Taking user choice
    choice = int(input("Enter your choice (1-4): "))

    # Step 4: Add Expense
    if choice == 1:
        amount = float(input("Enter expense amount: "))
        category =input("Enter category (Food, Travel, Shopping): ")

         # update existing category or create new one
        if category in expenses:
            expenses[category] += amount   # add new expense to this category
        else:
            expenses[category] = amount    # create new category entry
            print(f"Added {amount} in {category}\n")

    # Step 5: Show total expenses
    elif choice == 2:
        total = sum(expenses.values())       # calculate sum of all category expenses
        print(f"Total Spent = {total}\n")  # display overall spending

    # Step 6: Show per-category expense breakdown
    elif choice == 3:
        if expenses:   # check any expense is recorded
            for cat, amt in expenses.items():  # loop through each category and its amount
                print(f"Category: {cat} | Amount: {amt}")   # display category and expense
                
        else:
            print("No expenses recorded yet!")     # show this message if no data is found
        print()

    # Step 7: Exit the program
    elif choice == 4:
        print("Exiting... Thank you for using Expense Tracker!")
        break    # termiante the loop

    # Step 8: Handle invalid input
    else:
        print("\nInvalid choice! Please enter between (1-4).\n")
