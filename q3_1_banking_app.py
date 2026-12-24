# Name: <Your Name>
# Roll Number: <Your Roll Number>
# Unit: 3
# Question Number: 3.1 - Multi-Account Banking Application

class BankAccount:
    total_accounts = 0
    interest_rate = 4.5  # in percent

    def __init__(self, acc_no, holder_name, initial_balance=0.0):
        self._acc_no = acc_no            # Protected
        self.holder_name = holder_name
        self.__balance = float(initial_balance)  # Private
        self.history = [f"Account opened with Rs. {initial_balance:.2f}"]
        BankAccount.total_accounts += 1

    @staticmethod
    def validate_account_number(acc_no):
        return acc_no.isdigit() and len(acc_no) >= 6

    @classmethod
    def update_interest_rate(cls, new_rate):
        cls.interest_rate = new_rate

    def deposit(self, amount):
        if amount <= 0:
            print("Deposit amount must be positive.")
            return False
        self.__balance += amount
        self.history.append(f"Deposited Rs. {amount:.2f}")
        return True

    def withdraw(self, amount):
        if amount <= 0:
            print("Withdrawal amount must be positive.")
            return False
        if amount > self.__balance:
            print("Insufficient balance (Overdraft not allowed).")
            return False
        self.__balance -= amount
        self.history.append(f"Withdrew Rs. {amount:.2f}")
        return True

    def transfer(self, target_account, amount):
        if self.withdraw(amount):
            target_account.deposit(amount)
            self.history.append(f"Transferred Rs. {amount:.2f} to {target_account._acc_no}")
            return True
        return False

    def display(self):
        print(f"Account: {self._acc_no} | Holder: {self.holder_name} | Balance: Rs. {self.__balance:.2f}")

def main():
    accounts = {}
    while True:
        print(f"\n--- Banking System (Total Accounts: {BankAccount.total_accounts} | Rate: {BankAccount.interest_rate}%) ---")
        print("1. Create Account")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Transfer")
        print("5. View Account & History")
        print("6. Update Interest Rate")
        print("7. Exit")

        choice = input("Enter choice: ").strip()
        if choice == "1":
            acc_no = input("Enter account number (>=6 digits): ").strip()
            if not BankAccount.validate_account_number(acc_no) or acc_no in accounts:
                print("Invalid or duplicate account number.")
                continue
            name = input("Enter holder name: ").strip()
            bal = float(input("Enter initial balance: "))
            accounts[acc_no] = BankAccount(acc_no, name, bal)
            print("Account created.")
        elif choice == "2":
            acc_no = input("Account number: ").strip()
            if acc_no in accounts:
                amt = float(input("Deposit amount: "))
                if accounts[acc_no].deposit(amt):
                    print("Deposit successful.")
            else:
                print("Account not found.")
        elif choice == "3":
            acc_no = input("Account number: ").strip()
            if acc_no in accounts:
                amt = float(input("Withdraw amount: "))
                if accounts[acc_no].withdraw(amt):
                    print("Withdrawal successful.")
            else:
                print("Account not found.")
        elif choice == "4":
            src = input("From account: ").strip()
            dst = input("To account: ").strip()
            if src in accounts and dst in accounts:
                amt = float(input("Transfer amount: "))
                if accounts[src].transfer(accounts[dst], amt):
                    print("Transfer successful.")
            else:
                print("One or both accounts not found.")
        elif choice == "5":
            acc_no = input("Account number: ").strip()
            if acc_no in accounts:
                accounts[acc_no].display()
                print("History:")
                for entry in accounts[acc_no].history:
                    print("  -", entry)
            else:
                print("Account not found.")
        elif choice == "6":
            rate = float(input("Enter new interest rate (%): "))
            BankAccount.update_interest_rate(rate)
            print("Interest rate updated.")
        elif choice == "7":
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()
