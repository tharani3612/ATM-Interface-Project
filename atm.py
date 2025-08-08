balance = 1000000  
user_pin = 7117 

def login():
    pin = int(input("Enter your 4-digit PIN: "))
    if pin == user_pin:
        print("Login successful!\n")
        return True
    else:
        print("Incorrect PIN. Access Denied.\n")
        return False

def show_menu():
    print("------ ATM Menu ------")
    print("1. Check Balance")
    print("2. Withdraw Money")
    print("3. Deposit Money")
    print("4. Exit")

def check_balance():
    print(f"Your current balance RS.{balance}\n")

def withdraw():
    global balance
    amount = int(input("Enter your amount: RS."))
    if amount > balance:
        print("Insufficient balance!\n")
    else:
        balance -= amount
        print(f"₹{amount} withdrawn. Remaining balance: ₹{balance}\n")

def deposit():
    global balance
    amount = int(input("Enter your deposit amount: RS."))
    balance += amount
    print(f"₹{amount} deposited. New balance: ₹{balance}\n")

def main():
    if login():
        while True:
            show_menu()
            choice = input("Enter your choice (1-4): ")

            if choice == '1':
                check_balance()
            elif choice == '2':
                withdraw()
            elif choice == '3':
                deposit()
            elif choice == '4':
                print("Thank you! Visit again.")
                break
            else:
                print("Invalid choice. Try again.\n")

main()
