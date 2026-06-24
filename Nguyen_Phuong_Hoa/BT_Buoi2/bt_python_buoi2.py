# 1. Tạo list gồm 5 số, tính tổng tất cả các số trong list.
numbers = [2,4,6,8,10]
print("Tong:", sum(numbers))
# 2. Viết chương trình in ra tất cả các phần tử của dict {"name": "Lan", "age": 25, "city": "Hà Nội"}.
information = {"name": "Lan", "age": 25, "city": "Hà Nội"}
print(information)
# 3. Khai báo biến sau:
a = 10
b = 3.5
c = True
d = None
e = "Python"
# In ra kiểu dữ liệu từng biến (type())
print (type(a), type(b), type(c), type(d), type(e))
# Tạo list scores
scores = [9,7,10,8,6]
# In ra điểm cao nhất
print("Diem cao nhat:", max(scores))
# Tính điểm trung bình
print("Diem trung binh", sum(scores)/len(scores))
# Thêm điểm 5 vào cuối list
scores.append(5)
print(scores)
#Tạo tuple birthday
birthday = (11,9,2025)
#In ra ngày tháng năm
print(birthday)
# Thay đổi giá trị trong tuple và quan sát lỗi 
birthday[0] = 15
# 4. Tạo dictionary student
student = {"name": "Lan", "age": 18, "email": "lan@gmail.com"}
#In ra tên và email
print(student["name"], student["email"])
# 5 Tạo set emails
emails = {"a@gmail.com", "b@gmail.com", "a@gmail.com"}
#Quan sát kết quả khi in set ra.
print(emails) # Kết quả hiện ra 2 giá trị email không lặp và theo thứ tự ngẫu nhiên
#Thêm "c@gmail.com".
emails.add("c@gmail.com")
print(emails)
#Thử xóa "d@gmail.com" bằng remove và bằng discard, giải thích sự khác nhau.
emails.remove("d@gmail.com") # Báo lỗi khi remove email không có trong set
emails.discard("d@gmail.com") # Không báo lỗi khi discard email không có trong set