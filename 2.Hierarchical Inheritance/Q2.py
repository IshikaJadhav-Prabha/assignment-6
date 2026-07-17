class BankAccount:
    def account_type(self):
        print("This is a Bank Account")

class SavingsAccount(BankAccount):
    def account_type(self):
        print("Savings Account")

class CurrentAccount(BankAccount):
    def account_type(self):
        print("Current Account")

class FixedDepositAccount(BankAccount):
    def account_type(self):
        print("Fixed Deposit Account")

s = SavingsAccount()
c = CurrentAccount()
f = FixedDepositAccount()

s.account_type()
c.account_type()
f.account_type()