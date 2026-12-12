# Mini Banking System

A menu-driven **Mini Banking System** written in Python for a lab exam project. It uses a procedural programming style (no OOP, no `if __name__ == "__main__":` guard, and no `try`/`except` exception handling).

## Project Structure

- `mini_banking_system.py` — Main Python program containing all banking operations and validation logic.
- `README.md` — Project documentation.

## Requirements

- Python 3.x (uses only the built-in `random` module, no external packages required).

## Features & Validation Rules

1. **Create Account (`create_account`)**
   - Prompts for the account holder's name (cannot be empty).
   - Automatically generates a unique **10-digit account number** using `random.randint(1000000000, 9999999999)`.
   - Prompts for an initial deposit (`0` or more).
   - Stores the account in the `accounts` dictionary as `accounts[acc_num] = {"name": holder_name, "balance": initial_deposit}`.

2. **Deposit Money (`deposit_money`)**
   - Prompts for a 10-digit account number and verifies it exists.
   - Prompts for a deposit amount (must be numeric and greater than `0`).
   - Adds the amount to the account's balance and prints the updated balance.

3. **Withdraw Money (`withdraw_money`)**
   - Prompts for a 10-digit account number and verifies it exists.
   - Prompts for a withdrawal amount (must be numeric and greater than `0`).
   - Checks that the withdrawal amount does not exceed the current balance (`Insufficient balance`).
   - Deducts the amount and prints the updated balance.

4. **Check Balance (`check_balance`)**
   - Prompts for a 10-digit account number and verifies it exists.
   - Displays the account number, holder name, and current balance formatted to 2 decimal places.

5. **Input Validation**
   - **Amount Validation (`get_valid_amount`)**: Rejects non-numeric strings (e.g., `abc`), negative numbers (e.g., `-50`), and `0` (for deposits/withdrawals) using string methods (`startswith("-")`, `replace(".", "", 1)`, `isdigit()`).
   - **Account Number Validation (`get_valid_account_number`)**: Ensures the entered account number is numeric and exactly 10 digits (`acc_num.isdigit() and len(acc_num) == 10`).

## How to Run

```powershell
python mini_banking_system.py
```

## Sample Usage

```text
=== Mini Banking System ===
1. Create Account
2. Deposit
3. Withdraw
4. Check Balance
5. Exit
Enter your choice (1-5): 1
Enter account holder name: Alice
Enter initial deposit amount (0 or more): -50
Amount cannot be negative.
Enter initial deposit amount (0 or more): abc
Invalid input! Please enter a numeric value.
Enter initial deposit amount (0 or more): 1000
Account created successfully!
Account Number: 4829103847 | Holder: Alice | Balance: 1000.00

=== Mini Banking System ===
1. Create Account
2. Deposit
3. Withdraw
4. Check Balance
5. Exit
Enter your choice (1-5): 2
Enter 10-digit account number: 4829103847
Enter amount to deposit: 500
Deposited 500.00. New balance: 1500.00

=== Mini Banking System ===
1. Create Account
2. Deposit
3. Withdraw
4. Check Balance
5. Exit
Enter your choice (1-5): 3
Enter 10-digit account number: 4829103847
Enter amount to withdraw: 2000
Transaction failed: Insufficient balance.

=== Mini Banking System ===
1. Create Account
2. Deposit
3. Withdraw
4. Check Balance
5. Exit
Enter your choice (1-5): 4
Enter 10-digit account number: 4829103847
Account: 4829103847 | Holder: Alice | Balance: 1500.00
```

## Python Concepts Used

- **Functions & Modularity**: `get_valid_amount`, `generate_account_number`, `get_valid_account_number`, `create_account`, `deposit_money`, `withdraw_money`, `check_balance`, `main`.
- **Nested Dictionaries (`dict`)**: `accounts` maps each 10-digit account number to `{"name": ..., "balance": ...}`.
- **Control Flow**: `while True` loops, `if / elif / else`, `continue`, `break`, and `return None`.
- **String Methods & Slicing**: `.strip()`, `.isdigit()`, `.startswith("-")`, `.replace(".", "", 1)`, and `raw_value[1:]`.
- **String Formatting**: f-strings with `:.2f` for currency formatting.
- **Type Casting**: `float()` and `str()`.
- **Membership Operators**: `in` and `not in` for dictionary lookups.
- **`random` Module**: `random.randint()` for generating unique 10-digit account numbers.
