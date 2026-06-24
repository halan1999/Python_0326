class Product:
    def __init__(self, name: str, price: float, quantity: int):
        self.name = name
        self.price = price
        self.quantity = quantity
    def get_total_price(self):
        return (self.quantity * self.price)
    def display_info(self):
        print(f"San pham: {self.name}, Don gia: {self.price}, So luong: {self.quantity}, Tong gia tri: {self.get_total_price()}")

Product_1 = Product(name="Bot mi", price=15, quantity=2)
Product_1.display_info()