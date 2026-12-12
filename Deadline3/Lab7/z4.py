from abc import ABC, abstractmethod

class PaymentSystem(ABC):
    @abstractmethod
    def pay(self, amount):
        pass

    @abstractmethod
    def refund(self, amount):
        pass

class CreditCardPayment(PaymentSystem):
    def pay(self, amount):
        print(f"Оплата картой на сумму {amount}...")
    def refund(self, amount):
        print(f"Возврат на карту суммы {amount}...")

class PayPalPayment(PaymentSystem):
    def pay(self, amount):
        print(f"Оплата через PayPal на сумму {amount}...")
    def refund(self, amount):
        print(f"Возврат через PayPal суммы {amount}...")

# Проверка (раскомментируйте, чтобы увидеть ошибку)
# p = PaymentSystem() # TypeError: Can't instantiate abstract class

cc = CreditCardPayment()
cc.pay(100)