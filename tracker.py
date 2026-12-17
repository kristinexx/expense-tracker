# Expense Tracker - Installment 6
# Author: Kristine J. Ciano
# Tracks expenses as records in a list, with every job in its own function.


def print_banner():
    """Print the program banner."""
    print("=" * 40)
    print("\tEXPENSE TRACKER")
    print("\tFor your Expensive Needs.")
    print("=" * 40)


def print_menu():
    """Print the main menu."""
    print("\nMAIN MENU")
    print("[1] Add an expense")
    print("[2] View all expenses")
    print("[3] Show total spent")
    print("[4] Exit")


def print_footer(name):
    """Print the footer with the author's name."""
    print("-" * 40)
    print(f"Made by: {name}  |  Installment 6")
    print("=" * 40)


def calculate_tax(subtotal, tax_percent):
    """Return the tax for a subtotal at the given tax percent."""
    return subtotal * (tax_percent / 100)


def size_message(amount):
    """Return a message describing how big the expense is."""
    if amount > 200:
        return "Huge expense - are you sure?"
    elif amount > 100:
        return "Big expense."
    elif amount > 50:
        return "Moderate expense."
    else:
        return "Small expense."


def add_expense(expenses):
    """Ask for an expense, add it to the list, and print its size."""
    item = input("Item? ")
    amount = float(input("Amount? "))
    category = input("Category? ")

    expense = {"item": item, "amount": amount, "category": category}
    expenses.append(expense)

    print(f"  {size_message(amount)}")


def show_expenses(expenses):
    """Print every stored expense, numbered."""
    if len(expenses) == 0:
        print("  No expenses yet.")
        return

    number = 1
    for expense in expenses:
        item = expense["item"]
        category = expense["category"]
        amount = expense["amount"]
        print(f"  {number}. {item} ({category}):\t${amount}")
        number += 1


def show_total(expenses, tax_percent, budget):
    """Print the count, totals and budget verdict from the list."""
    count = len(expenses)
    subtotal = 0
    for expense in expenses:
        subtotal += expense["amount"]

    tax = calculate_tax(subtotal, tax_percent)
    total = subtotal + tax
    left = budget - total
    over_budget = total > budget

    print(f"  Expenses:     {count}")
    print(f"  Subtotal:     ${subtotal}")
    print(f"  Tax ({tax_percent}%):  ${tax}")
    print(f"  Grand total:  ${total}")

    if over_budget:
        print(f"  Over budget by ${total - budget}!")
    elif total >= budget * 0.90:
        print(f"  Careful: only ${left} left.")
    else:
        print(f"  Within budget. ${left} left.")


def main():
    """Run the whole expense tracker."""
    print_banner()

    name = input("\nWhat's your name? ")
    tax_percent = float(input("Tax rate %? "))
    budget = float(input("Your budget? "))

    print(f"Welcome, {name}!")

    expenses = []

    while True:
        print_menu()
        choice = input("Choose 1-4: ")

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            show_expenses(expenses)
        elif choice == "3":
            show_total(expenses, tax_percent, budget)
        elif choice == "4":
            print(f"Goodbye, {name}!")
            break
        else:
            print("  Please choose 1, 2, 3 or 4.")

    print_footer("Kristine J. Ciano")


main()