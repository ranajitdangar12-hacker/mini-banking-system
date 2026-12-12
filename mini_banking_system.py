"""Mini Banking System - Python Lab Exam Project."""

import random


def get_valid_amount(prompt, allow_zero=False):
    """Prompt the user until a valid numeric amount is entered."""
    while True:
        raw_value = input(prompt).strip()
        is_negative = raw_value.startswith("-")
        unsigned_value = raw_value[1:] if is_negative else raw_value

        if not unsigned_value.replace(".", "", 1).isdigit():
            print("Invalid input! Please enter a numeric value.")
            continue

        amount = float(raw_value)

        if allow_zero and amount < 0:
            print("Amount cannot be negative.")
            continue
        if not allow_zero and amount <= 0:
            print("Amount must be greater than zero.")
            continue

        return amount


def generate_account_number(accounts):
    """Generate a unique 10-digit account number."""
    while True:
        acc_num = str(random.randint(1000000000, 9999999999))
        if acc_num not in accounts:
            return acc_num


def get_valid_account_number(accounts):
    """Prompt for a 10-digit account number and verify it exists."""
    acc_num = input("Enter 10-digit account number: ").strip()
    if not (acc_num.isdigit() and len(acc_num) == 10):
        print("Invalid account number! Must be exactly 10 digits.")
        return None
    if acc_num not in accounts:
        print("Account not found.")
        return None
    return acc_num


def create_account(accounts):
    """Create a new bank account with a system-generated 10-digit account number."""
    holder_name = input("Enter account holder name: ").strip()
    if not holder_name:
        print("Account holder name cannot be empty.")
        return

    acc_num = generate_account_number(accounts)
    initial_deposit = get_valid_amount("Enter initial deposit amount (0 or more): ", allow_zero=True)
    accounts[acc_num] = {"name": holder_name, "balance": initial_deposit}
    print("Account created successfully!")
    print(f"Account Number: {acc_num} | Holder: {holder_name} | Balance: {initial_deposit:.2f}")


def deposit_money(accounts):
    """Deposit money into an existing account."""
    acc_num = get_valid_account_number(accounts)
    if acc_num is None:
        return

    amount = get_valid_amount("Enter amount to deposit: ")
    accounts[acc_num]["balance"] += amount
    print(f"Deposited {amount:.2f}. New balance: {accounts[acc_num]['balance']:.2f}")


def withdraw_money(accounts):
    """Withdraw money from an existing account."""
    acc_num = get_valid_account_number(accounts)
    if acc_num is None:
        return

    amount = get_valid_amount("Enter amount to withdraw: ")
    if amount > accounts[acc_num]["balance"]:
        print("Transaction failed: Insufficient balance.")
        return

    accounts[acc_num]["balance"] -= amount
    print(f"Withdrew {amount:.2f}. New balance: {accounts[acc_num]['balance']:.2f}")


def check_balance(accounts):
    """Display the balance of an existing account."""
    acc_num = get_valid_account_number(accounts)
    if acc_num is None:
        return

    account = accounts[acc_num]
    print(f"Account: {acc_num} | Holder: {account['name']} | Balance: {account['balance']:.2f}")


def main():
    """Run the Mini Banking System menu loop."""
    accounts = {}

    while True:
        print("\n=== Mini Banking System ===")
        print("1. Create Account")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Check Balance")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            create_account(accounts)
        elif choice == "2":
            deposit_money(accounts)
        elif choice == "3":
            withdraw_money(accounts)
        elif choice == "4":
            check_balance(accounts)
        elif choice == "5":
            print("Thank you for Banking With Us. Goodbye!")
            break
        else:
            print("Invalid choice. Please select an option between 1 and 5.")


main()
