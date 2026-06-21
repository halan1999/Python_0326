import json

with open("./BT_Day06/data/user_data.json", "r", encoding="utf-8") as data:
    try:
        user_data = json.load(data)
        print(f"Username: {user_data.get("username")}")
        print("Password ", user_data.get("password"))
        print("Email ", user_data.get("email"))

    except json.JSONDecodeError:
        print("JSON error")
    except FileNotFoundError:
        print("File not found")

print(user_data)