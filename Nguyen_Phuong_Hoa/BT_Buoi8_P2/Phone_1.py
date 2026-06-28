from bt_python_buoi8_Bai_1 import Phone

try:
    Phone_1 = Phone()

    Phone_1.use_app(0.5)
    Phone_1.display_battery()

    Phone_1.charge_phone(2)
    Phone_1.display_battery()
except Exception as e:
    print(e)