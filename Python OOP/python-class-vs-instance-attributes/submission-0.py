class BankAccount: 
    # TODO: Add class and instance attributes at their appropriate places
    total_accounts = 0
    total_balance = 0
    def __init__(self, name, balance=0) -> None:
        self.name = name
        self.balance = balance
        BankAccount.total_accounts += 1
        BankAccount.total_balance += balance

# TODO: Create two accounts
# TODO: Print the information using the mentioned format
accAlice = BankAccount("Alice", 1000)
accBob = BankAccount("Bob", 2000)

print(f"{accAlice.name}'s balance: ${accAlice.balance}")
print(f"{accBob.name}'s balance: ${accBob.balance}")
print(f"Total Accounts: {BankAccount.total_accounts}")
print(f"Total Balance: ${BankAccount.total_balance}")