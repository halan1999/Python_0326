# Sample
greeting = "Hello world"
abcuser_name1 = "automation_tester_01"
json_data = '{"id": 1, "name": "A"}'


# Test
user_name = "Lan Ha"

print(len(user_name))


# Check the length of user name
if 6 <= len(user_name) <= 20:
    print("valid")
else:
    print("not valid")


# Check element if it has text 
error_message = "Account does not exist"

if len(error_message) > 0:
    print("Test passed")
else:
    print("Test failed")


# up/low
print(user_name.upper())

print(user_name.lower())

# capitalize(): upper case 1st letter

# title(): upper case 1st letter of each word


# Compare if a == b :


# remove white space  at the beginning and the end 
name = "   lan ha.  "
print(name.strip())

# remove white space at the beginnning
print(name.lstrip())

# =======================================================================

# slicing
text = "Automation testing"

# Default value: start = 0, stop = n-1, step = 1
# 
subText = text[:10:] 
# Automation

subText = text[1] 
# u

print(subText)

print(text[-1])
# g

# get "testing"
print(text[11:18])

# reverse string
print(text[::-1])

# Phone number
phone_number = "+84901234567"
get_zip = phone_number[0:3]
print(get_zip)

# Practice in Automation 
success_message = "Order #DH-9876 is created"
start_pos = success_message.find("#")
order_id = success_message[start_pos:start_pos + 9]

print(order_id)

# Get session id
url = "[https://example.com/dashboard?session_id=abc123xyz&user=test](https://example.com/dashboard?session_id=abc123xyz&user=test)"

session_start = url.find("session_id")
print(session_start)

session_end = url.find("&")

session_id = url[session_start + 11:session_end]
print(session_id)

# ====================================================================

# split: from a string, create a new list 
fruitsString = "mango, banana, cherry, durian"

# Create a list from string
print(fruitsString.split(","))
# => ['mango', ' banana', ' cherry', ' durian']

# combine: from a list and create a new string 
fruitsList = ["mango", "banana", "cherry", "durian"]

print("-".join(fruitsList))

# => new string: mango-banana-cherry-durian

