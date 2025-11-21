# --- Simple In-Memory Banking System ---
# No sqlite3, json, os, or date/time modules used.

# Data storage (volatile, runtime only)
accounts = {}          # key: account_id, value: account dict
transactions = {}      # key: account_id, value: list of transaction dicts

next_account_id = 1
next_tx_id = 1
global_clock = 1       # Simulated timestamp counter

# --- Core Banking Functions ---

def register_account():
    global next_account_id
    print("\n--- Register New Account ---")
    username = input("Enter new username: ").strip()
    pin = input("Create a 4-6 digit PIN: ").strip()
    
    if not username:
        print("Error: Username cannot be empty.")
        return
    
    if not pin.isdigit() or not (4 <= len(pin) <= 6):
        print("Error: PIN must be 4-6 digits.")
        return
    
    # Check unique username
    for acc in accounts.values():
        if acc['username'] == username:
            print("Error: Username already taken.")
            return
    
    account = {
        'id': next_account_id,
        'username': username,
        'pin': pin,
        'balance': 0.0
    }
    accounts[next_account_id] = account
    transactions[next_account_id] = []
    print(f"Account created successfully! Your account ID: {next_account_id}")
    next_account_id += 1

def login():
    print("\n--- Account Login ---")
    username = input("Username: ").strip()
    pin = input("PIN: ").strip()
    
    for acc in accounts.values():
        if acc['username'] == username and acc['pin'] == pin:
            print("Login successful.")
            return acc
    print("Error: Invalid username or PIN.")
    return None

def deposit(account):
    global next_tx_id, global_clock
    try:
        amount = float(input("Enter deposit amount: ").strip())
    except:
        print("Invalid input. Please enter a numeric value.")
        return
    if amount <= 0:
        print("Deposit amount must be positive.")
        return
    account['balance'] += amount
    # Create transaction with simple increasing timestamp
    tx = {
        'tx_id': next_tx_id,
        'type': 'DEPOSIT',
        'amount': amount,
        'timestamp': f"time#{global_clock}"
    }
    transactions[account['id']].append(tx)
    next_tx_id += 1
    global_clock += 1
    print(f"Deposit successful. New balance: ${account['balance']:.2f}")

def withdraw(account):
    global next_tx_id, global_clock
    try:
        amount = float(input("Enter withdrawal amount: ").strip())
    except:
        print("Invalid input. Please enter a numeric value.")
        return
    if amount <= 0:
        print("Withdrawal amount must be positive.")
        return
    if account['balance'] < amount:
        print("Insufficient funds.")
        return
    account['balance'] -= amount
    tx = {
        'tx_id': next_tx_id,
        'type': 'WITHDRAW',
        'amount': amount,
        'timestamp': f"time#{global_clock}"
    }
    transactions[account['id']].append(tx)
    next_tx_id += 1
    global_clock += 1
    print(f"Withdrawal successful. New balance: ${account['balance']:.2f}")

def view_transaction_history(account):
    print(f"\n--- Transaction History for {account['username']} ---")
    tx_list = transactions.get(account['id'], [])
    if not tx_list:
        print("No transactions found.")
        return
    print(f"{'ID':<5} {'Type':<10} {'Amount':<10} {'Timestamp':<10}")
    print("-" * 40)
    for tx in tx_list:
        sign = '+' if tx['type'] == 'DEPOSIT' else '-'
        print(f"{tx['tx_id']:<5} {tx['type']:<10} {sign}${tx['amount']:<9.2f} {tx['timestamp']:<10}")

# --- Menu and Control Flow ---

def main_menu(account):
    while True:
        print("\n--- Main Menu ---")
        print(f"Logged in as: {account['username']} | Balance: ${account['balance']:.2f}")
        print("1. Deposit")
        print("2. Withdraw")
        print("3. View Transaction History")
        print("4. Logout")
        choice = input("Enter choice (1-4): ").strip()
        
        if choice == '1':
            deposit(account)
        elif choice == '2':
            withdraw(account)
        elif choice == '3':
            view_transaction_history(account)
        elif choice == '4':
            print("Logging out...")
            break
        else:
            print("Invalid choice. Please select 1-4.")

def initial_menu():
    while True:
        print("\n=== Simple Banking System ===")
        print("1. Register")
        print("2. Login")
        print("3. Exit")
        choice = input("Enter choice (1-3): ").strip()
        
        if choice == '1':
            register_account()
        elif choice == '2':
            user = login()
            if user:
                main_menu(user)
        elif choice == '3':
            print("Thank you for using the banking system. Goodbye.")
            break
        else:
            print("Invalid choice. Please select 1-3.")

# --- Program Entry Point ---
if __name__ == "__main__":
    print("Welcome to the In-Memory Banking System")
    initial_menu()
