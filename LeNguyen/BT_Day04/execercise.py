expected_messages = ["login successful", "Welcome"]
print(type(expected_messages))

actual_message = "Welcome"

if actual_message in expected_messages:
    print("Message valid")
else:
    print("Message invalid")


for i in range(100):
    if i % 7 == 0:
        print(i)

scores = [95,82,67,45,88,90,50]
for i in scores:
    if(i>=90):
        print(i," : xuat sac")
    elif (i>=70):
        print(i," : kha")
    elif (i>=50):
        print(i," : tb")
    elif (i<50):
        print(i," : yeu")



products = ["iPhone 13", "Samsung Galaxy", "Macbook Pro 16 inch", "Oppo Reno"]

for i in products:
    if i == "iPhone 13":
        print("Yes")
    else:
        print("No")

numbers = [2,5,8,11,14,17,20]

a = 0
for n in numbers:
    a += n

print(a)