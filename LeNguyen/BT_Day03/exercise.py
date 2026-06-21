
# 1.
text1 = " hello world "

print(len(text1))
# 13

newText1 = text1.strip()

print(len(newText1))
# 11

#########################################
# 2
name = "nGuyen le"

print(name.upper())
print(name.lower())
print(name.capitalize())
print(name.title())

#NGUYEN LE
#nguyen le
#Nguyen le
#Nguyen Le

#########################################
s = "Automation Testing"

word1 = s[0:10]
print(word1)

word2 = s[11:]
print(word2)

word3 = s[0:5]
print(word3)

word4 = s[len(s)-3:]
print(word4)

#########################################
messy_phone = " 090-123 4567 "

# Remove extra space on the left and right 
new_phone = messy_phone.strip()

print(new_phone)
# => 090-123 4567

# Replace - and white space 
new_phone1 = messy_phone.replace("-","").replace(" ","")

print(new_phone1)


# List
fruits = ["apple", "banana", "cherry"]

# List to string 
newStr = ",".join(fruits)

print(newStr)

# 
log = "ERROR: Login failed at 10:45"
if "ERROR" in log:
    print("error = true")
else:
    print("error = false")