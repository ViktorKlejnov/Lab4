class BankAccount:
    def __init__(self, balance):
        self.__balance = balance

    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            print(f"Снято {amount}. Остаток {self.__balance}")
        else:
            print("Недостаточно средств для выполнения операции")

acc = BankAccount(5000)
acc.withdraw(800)