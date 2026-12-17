# Expense Tracker - Installment 7
# Author: Kristine J. Ciano
# Saves expenses to expenses.csv, loads them back, and never crashes.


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
    print(f"Made by: {name}  |  Installment 7")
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


def ask_number(prompt):
    """Ask until the user types a number. Return it as a float."""
    while True:
        try:
            return float(input(prompt).strip())
        except ValueError:
            print("  Please enter a number, e.g. 4.50")


def load_expenses():
    """Read expenses.csv and return the list of expense records."""
    expenses = []
    try:
        file = open("expenses.csv", "r")
    except FileNotFoundError:
        print("No saved expenses yet.")
        return expenses

    for line in file:
        line = line.strip()
        if line == "":
            continue
        parts = line.split(",")
        if len(parts) != 3:
            continue
        try:
            amount = float(parts[1])
        except ValueError:
            continue
        expense = {"item": parts[0], "amount": amount, "category": parts[2]}
        expenses.append(expense)
    file.close()

    print(f"Loaded {len(expenses)} saved expenses.")
    return expenses


def save_expenses(expenses):
    """Rewrite expenses.csv with every expense in the list."""
    file = open("expenses.csv", "w")
    for expense in expenses:
        item = expense["item"]
        amount = expense["amount"]
        category = expense["category"]
        file.write(f"{item},{amount},{category}\n")
    file.close()


def add_expense(expenses):
    """Ask for an expense, add it, save the file, and print its size."""
    item = input("Item? ").strip().replace(",", "")
    amount = ask_number("Amount? ")
    category = input("Category? ").strip().lower()

    expense = {"item": item, "amount": amount, "category": category}
    expenses.append(expense)
    save_expenses(expenses)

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
        print(f"  {number}. {item} ({category}):\t${amount:.2f}")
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
    print(f"  Subtotal:     ${subtotal:.2f}")
    print(f"  Tax ({tax_percent}%):  ${tax:.2f}")
    print(f"  Grand total:  ${total:.2f}")

    if over_budget:
        print(f"  Over budget by ${total - budget:.2f}!")
    elif total >= budget * 0.90:
        print(f"  Careful: only ${left:.2f} left.")
    else:
        print(f"  Within budget. ${left:.2f} left.")


def main():
    """Run the whole expense tracker."""
    print_banner()

    expenses = load_expenses()

    name = input("What's your name? ").strip().title()
    tax_percent = ask_number("Tax rate %? ")
    budget = ask_number("Your budget? ")

    print(f"Welcome, {name}!")

    while True:
        print_menu()
        choice = input("Choose 1-4: ").strip()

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