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

        print("\nLog In Succesfull\n")
        print(f"======Welcome User {self.name}======")
        

account1 = BankAccount("Stuart", 5000)
account2 = BankAccount("Steve", 10000)

accounts = {
    "Stuart" : account1,
    "Steve" : account2
}   

while True:
    print("\n\nWELCOME TO THE TERMINAL BANK!\n\n")

    while True:

        user_acct_name = input("Please type your Account Name: ")
        user_acct_name = user_acct_name.strip()

        try:
            accounts[user_acct_name]
        except KeyError:
            print("========ERROR======\n======Please Enter a Valid Username======")
            continue

        accounts[user_acct_name].account_login()

        while True:

            print("\nWhat Would You Like To Do Today?")
            print("Type 1: Deposit")
            print("Type 2: Widthraw")
            print("Type 3: Check Balance")
            print("Type 4: Log Out")

            try:
                user_choice = int(input("\nType Here: "))
            except ValueError:
                print("Please type the correct input!\n")
                continue
            else:
                if user_choice == 1 or user_choice == 2 or user_choice == 3 or user_choice == 4:
                    print("Proceed\n")
                else:
                    print("Please type the correct Transaction Number!\n")
                    continue

            if user_choice == 1:
                print("1")
                accounts[user_acct_name].deposit()
            if user_choice == 2:
                accounts[user_acct_name].withdraw()
            if user_choice == 3:
                accounts[user_acct_name].check_balance()
            if user_choice == 4:
                print("\n======= LOGGING OUT ======\n")
                break
        #print(accounts[user_acct_name])

        print("\n====== LOG OUT SUCCEFULL ======\n")
        break

    print("\n====== THANK YOU FOR USING THE TERMINAL BANK ======\n")
    break




    