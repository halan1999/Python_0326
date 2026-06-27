#  Bài 1: Tính Đóng gói (Encapsulation) - Chiếc Điện thoại
# Ý tưởng: Một chiếc điện thoại che giấu đi các chi tiết phức tạp bên trong (pin, chip xử lý). Bạn chỉ tương tác với nó qua các nút bấm hoặc màn hình. Bài tập này sẽ mô phỏng việc đó.

# Đề bài: Viết một class Phone để quản lý dung lượng pin.

# Trong hàm khởi tạo __init__, tạo một thuộc tính private tên là __battery_level và gán giá trị mặc định là 100.

# Viết một phương thức public tên là use_app(self, hours):

# Mỗi giờ sử dụng sẽ làm giảm __battery_level đi 10.

# Nếu pin xuống dưới 0, hãy gán nó bằng 0.

# Viết một phương thức public tên là charge_phone(self, hours):

# Mỗi giờ sạc sẽ làm tăng __battery_level lên 20.

# Nếu pin vượt quá 100, hãy gán nó bằng 100.

# Viết một phương thức public tên là display_battery(self) để in ra dung lượng pin hiện tại.

class Phone:
    def __init__(self):
        self.__battery_level = 100

    def use_app(self,hours):
        self.__battery_level = self.__battery_level - (10*hours)
        if (self.__battery_level < 0):
            self.__battery_level = 0

    def charge_phone(self, hours):
        self.__battery_level = self.__battery_level + (20*hours)
        if (self.__battery_level > 110):
            self.__battery_level = 100

    def display_battery(self):
        print(f"Battery level: {self.__battery_level}")
    
phone = Phone()
phone.use_app(3)
phone.display_battery()
phone.charge_phone(1)
phone.display_battery()