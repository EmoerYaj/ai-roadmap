# Create a simulation of a bank transaction.
# Where user can log in, deposit, withdraw and check balance


class BankAccount:
    def __init__(self, name, balance):
        self.name = name
        self.balance = balance

    def deposit(self):
        while True:
            try:
                amount_to_be_deposit = int(input("\nHow Much would you like to deposit? : "))

                if amount_to_be_deposit <= 0:
                    print("\nERROR!!!\nPlease enter amount greater than 0.\n")
                    continue
                
            except ValueError:
                print("\nPlease Enter a valid number\n")
            else:
                self.balance += amount_to_be_deposit
                print("\n------Transaction Successful!-----\n")
                break


    def withdraw(self):
        while True:
            try:
                amount_to_be_withdrawn = int(input("\nHow Much would you like to widthraw? : "))

                if amount_to_be_withdrawn > self.balance:
                    print("\nERROR!!!\nInsufficient funds.\n")
                    continue

                if amount_to_be_withdrawn <= 0:
                    print("\nERROR!!!\nPlease enter amount greater than 0.\n")
                    continue

            except ValueError:
                print("\nPlease Enter a valid number\n")
                continue

            else:
                self.balance -= amount_to_be_withdrawn
                print("\n------Transaction Successful!-----\n")
                break

    def check_balance(self):
        print(f"Your Current Balance is {self.balance}")

    def account_login(self):

        while True:

            user_name = input("\nPlease Enter your Username: ")

            if user_name != self.name:
                print("\nPlease enter a valid username.\n")
                continue

            print("\nLog In Succesfull")
            break
        




accounts = [
    account1 = BankAccount("Stuart", 5000),
    account2 = BankAccount("Steve", 10000)
]        


account1 = BankAccount("Stuart", 5000)
account2 = BankAccount("Steve", 10000)

while True:
    print("\n\nWELCOME TO THE TERMINAL BANK!\n\n")

    while True:


        break

    break




    