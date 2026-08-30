numbers = [1, 2, 7,4.5 , -5, 6]

info = ["a", 18, "1/1/2021", "123 abc", "a@gmail.com", 5.5]



empty = []

# Access element
print(numbers[3])

# Last element
print(numbers[-1])

# element next to last element, from -1 -2 -3
print(numbers[-2])

# update
numbers[1] = 9

numbers[-1] = 0

print(numbers)

# Add
fruits = ["mango", "water melon", "banana", "apple", "durian"]
fruits.append("orange")

print(fruits)

fruits.insert(2, "kiwi")

print(fruits)

fruits.remove("durian")

fruits.pop(-1)

# length
print(len(fruits))


###

employees = [
    ["a", 18, "engineer"],
    ["b", 19, "lead"],
    ["c", 20, "dev"]
]

for e in employees:
    for item in e:
        print(item)

# functions
print(sum(numbers))
print(len(numbers))
print(min(numbers))
print(sum(numbers) / len(numbers))