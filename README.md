# Simple Banking System

## Overview
It demonstrates the core banking functionalities of account registration, login, deposit, withdrawal, and transaction history management using in-memory volatile data structures.

The system is designed for educational purposes and small-scale usage where data persistence between runs is not necessary.

## Features
- User registration with unique usernames and 4-6 digit PINs.  
- Secure login using username and PIN.  
- Deposit funds with validation.  
- Withdraw funds with balance check.  
- View detailed transaction history during the session.  
- Simple, menu-driven command line interface.  
- Each transaction is logged with a simulated timestamp.  
- Fully operates without any disk-based or external database storage.  

## Limitations
- All data is lost when the program exits (no persistence).  
- Timestamps are simulated using a simple counter due to restricted module usage.  
- PINs are stored as plain strings in memory (not encrypted or hashed).  
- Intended for demonstration and learning, not for production use.  

## Usage Instructions
1. Run the program by executing the Python script:  
2. At the initial menu, choose one of the options: Register, Login, or Exit.  
3. Register a new account by entering a username and a 4-6 digit PIN.  
4. Login with your username and PIN.  
5. Use the main menu to deposit money, withdraw money, or view your transaction history as shown:  
6. Select Logout to exit the user session or Exit to close the program.

## Code Structure
- Entire application contained in a single Python script for simplicity.  
- Uses Python dictionaries and lists to store accounts and transactions during runtime.  
- Simulated incremental timestamps to track transactions due to module restrictions.

## Requirements
- Python 3.x (no external dependencies required).

## Future Enhancements
- Add persistent storage to maintain data between sessions.  
- Implement password hashing for better security.  
- Use real timestamps once date/time modules become available.  
- Modularize the codebase for improved maintainability.  
- Build test suites for reliable functionality assurance.  

---

This README provides all necessary details to understand, use, and extend the Simple Banking System as described in the example interaction.

## Example

## Simple Banking System 

- Register

- Login

- Exit

- Enter choice (1-3): 1

## --- Register New Account ---
- Enter new username: alice
- Create a 4-6 digit PIN: 1234
- Account created successfully! Your account ID: 1

##  Simple Banking System 

- Register

- Login

- Exit
- 
Enter choice (1-3): 2

## --- Account Login ---

- Username: alice
- PIN: 1234
- Login successful.

## --- Main Menu ---

- Logged in as: alice | Balance: $0.00

- Deposit

- Withdraw

- View Transaction History

- Logout
  
Enter choice (1-4): 1
Enter deposit amount: 100
Deposit successful. New balance: $100.00

## --- Main Menu ---

- Logged in as: alice | Balance: $100.00

- Deposit

- Withdraw

- View Transaction History

- Logout

Enter choice (1-4): 3

## --- Transaction History for alice ---

- ID Type Amount Timestamp
- 1 DEPOSIT +$100.00 time#1
