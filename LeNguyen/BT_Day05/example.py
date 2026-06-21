# a = 5
# b = "3"

# try:
#     if (a-b) < 0:
#         print(a)

# except ValueError:
#     print("invalid value")

# a = input("Input number a: ")
# b = 5

# try:
#     if (a % 2 == 0):
#         print(a)
# except(ValueError, ZeroDivisionError):
#     print("Invalid error ")

try:
    # input: always returns a string
    # If you enter a number, compare a string to an integer throws a TypeError
    age_input = int(input("Input your age: "))

    if (age_input >= 0):
        print("Your age is: ", age_input)
    else:
        print("Your age can not less than 0")
except ValueError, TypeError:
    print("Please input a number ", ValueError)