import json

data = open("./BT_Day06/user_data.json", "r")

# read mode

user_data = json.load(data)

# need to close
data.close()

print(user_data)


