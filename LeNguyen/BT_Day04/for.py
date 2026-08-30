fruits = ["mango", "durian", "apple", "cherry"]

for fruit in fruits: 
    print("I like : ", fruit)


for s in "Automation":
    print(s)

# Dictionary
employee = {
    "name": "Lan",
    "age": 18,
    "email": "lan@gmail.com"
}

for key in employee:
    print(key)
    print(employee[key])

# List
numbers = [1,2,3,4,5,6,7,8,9,10]
for number in numbers: 
    print(number)
    if(number == 2):
        print("Done")
        break

print("Next")

# Find even number
for number in numbers: 
    if((number % 2 == 0) and (number > 5)):
        continue
    print(number)