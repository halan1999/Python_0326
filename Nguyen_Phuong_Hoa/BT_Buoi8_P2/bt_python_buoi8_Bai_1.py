#📦 Bài 1: Tính Đóng gói (Encapsulation) - Chiếc Điện thoại
class Phone:
    def __init__(self):
        self.__battery_level = 100
    def use_app(self, hours):
        self.__battery_level = self.__battery_level - 10*hours
        if self.__battery_level <= 0:
            self.__battery_level = 0
    def charge_phone(self, hours):
        self.__battery_level = self.__battery_level + 20*hours
        if self.__battery_level >= 100:
            self.__battery_level = 100
    def display_battery(self):
        print(f"Dung luong pin hien tai la: {self.__battery_level}%")
