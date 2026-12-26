class BankAccount:
    bank_name = "Python Bank"
    __total_accounts = 0

    def __init__(self, owner, balance):
        self._owner = owner
        self.__balance = balance if BankAccount.validate_amount(balance) else 0
        BankAccount.__total_accounts += 1
        self.__account_number = f"AN{BankAccount.__total_accounts:04d}"

    def deposit(self, amount):
        if not BankAccount.validate_amount(amount):
            print("Deposit failed: amount must be a positive number")
            return False
        self.__balance += amount
        return True

    def withdraw(self, amount):
        if not BankAccount.validate_amount(amount):
            print("Withdrawal failed: amount must be a positive number")
            return False
        if amount > self.__balance:
            print("Withdrawal failed: insufficient funds")
            return False
        self.__balance -= amount
        return True

    def check_balance(self):
        return self.__balance

    def get_account_number(self):
        return self.__account_number

    def change_owner(self, new_owner):
        self._owner = new_owner

    @classmethod
    def get_total_accounts(cls):
        return cls.__total_accounts

    @staticmethod
    def validate_amount(amount):
        return isinstance(amount, (int, float)) and 0 < amount < float("inf")

    def __str__(self):
        return f"Account: {self.__account_number} | Owner: {self._owner}"


if __name__ == "__main__":
    first = BankAccount("Giorgi Maisuradze", 500)
    second = BankAccount("Nino Beridze", -100)

    print(BankAccount.bank_name)
    print(first)
    print(second)

    first.deposit(200)
    first.withdraw(100)
    first.withdraw(1000)
    second.deposit(-50)

    print(first.check_balance())
    print(second.check_balance())
    print(first.get_account_number())

    second.change_owner("Nino Kapanadze")
    print(second)
    print(BankAccount.get_total_accounts())
