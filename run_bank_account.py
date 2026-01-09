from bank_account import BankAccount

account = BankAccount("John Doe", 1000.0)

account.deposit(500.0)
account.deposit(-100.0)  

account.withdraw(200.0)
account.withdraw(1500.0)  
account.withdraw(-50.0)   

print(f"Current balance: ${account.get_balance():.2f}")