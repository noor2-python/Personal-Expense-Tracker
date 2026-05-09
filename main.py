#!/usr/bin/env python
# coding: utf-8

# In[6]:


expenses = []
categories = ["Food", "Transport", "Shopping", "Education", "Other"]

def add_expense():
    print("\n--- Add New Expense ---")
    description = input("Enter expense description: ").strip().title()

    try:
        amount = float(input("Enter amount (OMR): "))
    except ValueError:
        print("Error: Please enter a valid number for the amount.")
        return

    category = input("Enter category: ").strip().capitalize()

    if category not in categories:
        categories.append(category)

    expense_item = {
        "description": description,
        "amount": amount,
        "category": category
    }

    expenses.append(expense_item)
    print("Success: Expense added to the list!")

def update_expense():
    if len(expenses) == 0:
        print("No expenses available to update.")
        return

    view_expenses()
    try:
        index = int(input("Enter expense number to update: ")) - 1

        if index < 0 or index >= len(expenses):
            print("Invalid expense number.")
            return

        new_description = input("Enter new description: ").strip().title()
        new_amount = float(input("Enter new amount: "))
        new_category = input("Enter new category: ").strip().capitalize()

        expenses[index]["description"] = new_description
        expenses[index]["amount"] = new_amount
        expenses[index]["category"] = new_category

        print("Expense updated successfully.")
    except ValueError:
        print("Invalid input.")

def delete_expense():
    if len(expenses) == 0:
        print("No expenses available to delete.")
        return

    view_expenses()
    try:
        index = int(input("Enter expense number to delete: ")) - 1

        if index < 0 or index >= len(expenses):
            print("Invalid expense number.")
            return

        del expenses[index]
        print("Expense deleted successfully.")
    except ValueError:
        print("Invalid input.")

def view_expenses():
    if len(expenses) == 0:
        print("\nNotice: The expense list is currently empty.")
    else:
        print("\n--- List of All Expenses ---")
        print("No. | Description | Amount | Category")
        print("-" * 45)

        counter = 1
        for item in expenses:
            print(f"{counter}   | {item['description']:<12} | {item['amount']:<6} OMR | {item['category']}")
            counter = counter + 1

def view_first_two_expenses():
    print("\n--- First Two Expenses (Slicing) ---")
    if len(expenses) == 0:
        print("List is empty.")
    else:
        # Using slicing from Chapter 6
        sliced_data = expenses[:2]
        for item in sliced_data:
            print(item)

def calculate_summary():
    if len(expenses) == 0:
        return 0.0, 0.0

    total_spending = 0.0
    highest_amount = 0.0

    for item in expenses:
        total_spending = total_spending + item["amount"]
        if item["amount"] > highest_amount:
            highest_amount = item["amount"]

    return total_spending, highest_amount

def show_summary():
    total, highest = calculate_summary()
    print("\n--- Financial Summary Report ---")
    print("Total Amount Spent  :", total, "OMR")
    print("Highest Single Spend:", highest, "OMR")
    print("Total Items Tracked :", len(expenses))

def show_categories():
    print("\nAvailable Categories:")
    print(", ".join(categories))

def main_menu():
    running = True
    while running:
        print("\n================================")
        print("   PERSONAL EXPENSE TRACKER")
        print("================================")
        print("1. Add a New Expense")
        print("2. Update Expense")
        print("3. Delete Expense")
        print("4. View All Expenses")
        print("5. View First Two Expenses")
        print("6. View Financial Summary")
        print("7. Show Categories")
        print("8. Exit Program")

        choice = input("\nPlease select an option (1-8): ").strip()

        if choice == "1":
            add_expense()
        elif choice == "2":
            update_expense()
        elif choice == "3":
            delete_expense()
        elif choice == "4":
            view_expenses()
        elif choice == "5":
            view_first_two_expenses()
        elif choice == "6":
            show_summary()
        elif choice == "7":
            show_categories()
        elif choice == "8":
            print("Exiting... Thank you for using the tracker!")
            running = False
        else:
            print("Invalid Option! Please enter a number between 1 and 8.")

if __name__ == "__main__":
    main_menu()


# In[ ]:




