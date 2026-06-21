# key-value
employees = {
    "name": "A", 
    "age": 18, 
    "phoneNo": "123"}

print(employees["age"])

# add
employees["address"] = "ha noi"


# update
employees.update({"age": 30}) 

employees["phoneNo"] = "345"

del employees["phoneNo"]

employees.pop("age")

print(employees)