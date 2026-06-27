# Bài 3: Automation - LoginPage Object Tạo một class LoginPage hoàn chỉnh (không cần chạy Selenium thật, chỉ cần viết code).

# __init__(self, driver): Lưu lại driver.

# Thuộc tính: username_locator, password_locator, login_button_locator.

# Phương thức enter_username(self, username): Giả lập việc tìm element username và gõ username vào. Dùng print() để mô phỏng.

# Phương thức enter_password(self, password): Tương tự cho password.

# Phương thức click_login(self): Tương tự cho nút login.

# Phương thức login(self, username, password): Gọi 3 phương thức trên theo đúng thứ tự để thực hiện toàn bộ quy trình đăng nhập.

class LoginPage:

    def __init__(self, driver):
        self.driver = driver

        # Thuộc tính locator
        self.username_locator = "id=username"
        self.password_locator = "id=password"
        self.login_button_locator = "id=login-button"

    def enter_username(self, username):
        print(f"[LoginPage] Tìm element bằng locator: '{self.username_locator}'")
        print(f"[LoginPage] Nhập username: '{username}'")

    def enter_password(self, password):
        print(f"[LoginPage] Tìm element bằng locator: '{self.password_locator}'")
        print(f"[LoginPage] Nhập password: '{password}'")

    def click_login(self):
        print(f"[LoginPage] Tìm element bằng locator: '{self.login_button_locator}'")
        print("[LoginPage] Click nút Login")

    def login(self, username, password):
        print("\n[LoginPage] === Bắt đầu quy trình đăng nhập ===")
        self.enter_username(username)
        self.enter_password(password)
        self.click_login()
        print("[LoginPage] === Quy trình đăng nhập hoàn tất ===\n")
