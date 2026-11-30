class NotificationService():
    def send_receipt(self,user,amount):
        print(f"NotificationService: sent {amount} to {user}")
    pass
class Wallet:
    cash_back = 0.05

    def __init__(self,user,balance):
        self.user = user
        self.__balance = balance
        self.notifier = NotificationService()

    def get_balance(self):
        print(self.__balance)

    

    @classmethod
    def update_cashback(cls,new_cashback):
        cls.cash_back = new_cashback

    @staticmethod
    def is_valid_amount(amount):
        if amount > 0:
            return True
        else:
            False

    def pay(self,amount):
            if  Wallet.is_valid_amount is False or amount > self.__balance:
                print("Invalid or insufficient balance!")
            else:
                self.__balance = self.__balance - amount + Wallet.cash_back
                self.notifier.send_receipt(self.user,amount)


class VIPWallet(Wallet):
    def __init__(self, user, balance,tier):
        super().__init__(user,balance)
        self.tier = tier 

    def pay(self,amount):
        print(f"{self.tier} VIP processingpayment... ")
        super().pay(amount)

user = input("Enter userName:")
balance = int(input("Enter balance:"))
w1 = Wallet(user,balance)
w1.pay(100)
w1.get_balance()