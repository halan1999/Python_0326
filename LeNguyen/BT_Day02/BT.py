# 1. Tạo list gồm 5 số, tính tổng tất cả các số trong list.
numbersList = [1,2,3,4,5]
print("Sum = ",sum(numbersList))

# 2. Viết chương trình in ra tất cả các phần tử của dict {"name": "Lan", "age": 25, "city": "Hà Nội"}.
employeeDictionary = {"name": "Lan",
                      "age": 25,
                      "city": "Ha Noi"}

for key,value in employeeDictionary.items():
    print(key,value)

"""
Để in ra tất cả các phần tử (bao gồm cả khóa và giá trị) của một dictionary trong Python, cách phổ biến và rõ ràng nhất là sử dụng phương thức .items() kết hợp với vòng lặp for.

Dưới đây là mã nguồn thực hiện yêu cầu của bạn:

Python
# Khởi tạo dictionary
my_dict = {"name": "Lan", "age": 25, "city": "Hà Nội"}

# Duyệt qua các phần tử và in ra
for key, value in my_dict.items():
    print(f"{key}: {value}")
Giải thích chi tiết:
my_dict.items(): Phương thức này trả về một danh sách các cặp tuple (khóa, giá trị) có trong dictionary.

key, value: Đây là kỹ thuật unpacking (mở gói) trong Python, giúp bạn gán trực tiếp tên khóa vào biến key và giá trị tương ứng vào biến value ở mỗi vòng lặp.

f"{key}: {value}": Sử dụng f-string để định dạng chuỗi đầu ra cho đẹp mắt và dễ đọc.

Một vài cách khác (tùy mục đích):
Chỉ in ra các khóa (keys):

Python
for key in my_dict:
    print(key)
Chỉ in ra các giá trị (values):

Python
    for value in my_dict.values():
        print(value)
    ```

*   **In trực tiếp cả dictionary (dành cho mục đích debug nhanh):**
    
```python
    print(my_dict)
    ```
"""


a = 10
b = 3.5
c = True
d = None
e = "Python"

print(type(a))
print(type(b))
print(type(c))
print(type(d))
print(type(e))

scoresList = [9,7,10,8,6]

print("Max score = ", max(scoresList))
print("Avg score = ", sum(scoresList)/len(scoresList))

# Append 5
scoresList.append(5)

# Tuple 
birthday = (11, 9, 2025)

for i in birthday:
    print(i)

print(birthday[0])

# Thử thay đổi tuple (sẽ lỗi)
try:
    birthday[0] = 12
except TypeError as e:
    print("Loi khi thay doi tuple:", e)

# Create dictionary
student = {"name": "Lan",
           "age": 18,
           "email": "a@gmail.com"}

print("Name " , student["name"])
print("Email", student["email"])

# Set
emails = {"a@gmail.com", "b@gmail.com", "a@gmail.com"}

print(emails)
# {'a@gmail.com', 'b@gmail.com'}

# Add
emails.add("c@gmail.com")

print(emails)
#{'c@gmail.com', 'b@gmail.com', 'a@gmail.com'}

# Delete
emails.remove("d@gmail.com")  # sẽ lỗi nếu không tồn tại
emails.discard("d@gmail.com")  # không lỗi nếu không tồn tại