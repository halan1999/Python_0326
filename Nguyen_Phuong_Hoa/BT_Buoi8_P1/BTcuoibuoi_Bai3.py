class LoginPage:
    def __init__(self, driver):
        self.driver = driver
        self.username_locator = "#username"
        self.password_locator = "#password"
        self.login_button_locator = "#btnLogin"
    def enter_username(self, username):
        print(f"Find element: {self.username_locator}")
        print(f"Input username la: {username}")
    def enter_password(self, password):
        print(f"Find element: {self.password_locator}")
        print(f"Input password la: {password}")
    def click_login(self):
        print(f"Click: {self.login_button_locator}")
    def login(self, username, password):
        self.enter_username(username)
        self.enter_password(password)
        self.click_login()

Page = LoginPage("driver")
Page.login("phuonghoanguyen97@gmail.com", "Hoa1997!")