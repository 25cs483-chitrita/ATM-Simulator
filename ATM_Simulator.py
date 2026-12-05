
class ATM:

    def __init__(self):
        self.pin = "1234"
        self.balance = 5000

    # User Login
    def login(self):
        attempts = 3

        while attempts > 0:
            entered_pin = input("Enter your ATM PIN: ")

            if entered_pin == self.pin:
                print("\nLogin Successful!")
                return True
            else:
                attempts -= 1
                print("Incorrect PIN!")
                print("Attempts remaining:", attempts)

        print("\nYour account is locked due to multiple incorrect attempts.")
        return False

    # Check Balance
    def check_balance(self):
        print("\nYour Current Balance: Rs.", self.balance)

    # Deposit Money
    def deposit(self):
        try:
            amount = float(input("\nEnter amount to deposit: Rs. "))

            if amount > 0:
                self.balance += amount
                print("Amount deposited successfully!")
                print("Updated Balance: Rs.", self.balance)
            else:
                print("Invalid deposit amount!")

        except ValueError:
            print("Invalid input! Enter numbers only.")

    # Withdraw Money
    def withdraw(self):
        try:
            amount = float(input("\nEnter amount to withdraw: Rs. "))

            if amount <= 0:
                print("Invalid withdrawal amount!")

            elif amount <= self.balance:
                self.balance -= amount
                print("Please collect your cash.")
                print("Remaining Balance: Rs.", self.balance)

            else:
                print("Insufficient Balance!")

        except ValueError:
            print("Invalid input! Enter numbers only.")

    # ATM Menu
    def menu(self):
        while True:
            print("\n===== ATM MENU =====")
            print("1. Check Balance")
            print("2. Deposit")
            print("3. Withdraw")
            print("4. Exit")

            choice = input("Enter your choice: ")

            if choice == "1":
                self.check_balance()

            elif choice == "2":
                self.deposit()

            elif choice == "3":
                self.withdraw()

            elif choice == "4":
                print("\nThank you for using our ATM!")
                break

            else:
                print("Invalid choice! Please select 1 to 4.")


# Main Program
atm = ATM()

if atm.login():
    atm.menu()
1234