#Bài 4: Tính trừu tượng (Abstraction) - Thanh toán online
from abc import ABC, abstractmethod
class PaymentGateway(ABC):
    @abstractmethod
    def process_payment(self, amount):
        pass
class MomoPayment(PaymentGateway):
    def process_payment(self, amount):
        print(f"Đang xử lý thanh toán Momo số tiền {amount}... Vui lòng quét mã QR")
class CreditCardPayment(PaymentGateway):
    def process_payment(self, amount):
        print(f"Đang xử lý thanh toán thẻ tín dụng số tiền {amount}... Vui lòng nhập số thẻ")

Momo  = MomoPayment()
Momo.process_payment(500)

Creditcard = CreditCardPayment()
Creditcard.process_payment(10000)