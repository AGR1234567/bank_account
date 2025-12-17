class BankAccount:
    def __init__(self, name, age, account_number, current_balance, country):
        self.name=name
        self.age=age
        self.account_number=account_number
        self.current_balance=current_balance
        self.country=country
    
customer=BankAccount('Bob', 40, 12345678, 1234, 'UK')
print(f'The details of the customer are ... \nName:{customer.name}\nAge:{customer.age}\nAccount Number:{customer.account_number}\nBalance:{customer.current_balance}\nCountry:{customer.country}')
