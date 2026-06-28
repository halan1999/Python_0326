# Dành cho những bạn chưa làm
#1. Kiểm trả message đăng nhập xem có nằm trong danh sách sau:
expected_messages = ["Login succesfull", "Welcome"]              
actual_message = "Welcome"                                                               
#Nếu actual message nằm trong expected_messages thì in ra “Message valid” ngược lại thì in ra “Message invalid”
if actual_message in expected_messages:
    print("Message valid")
else:
    print("Message invalid")

#2.Tìm số chia hết cho 7 đầu tiên trong dãy từ 1 đến 100 và in ra màn hình
for i in range(1,101):
    if (i % 7 == 0):
        print(i)
        break

#3. Phân loại học lực theo điểm trong list sau:            
#Từ 90 điểm trở lên -> xuất sắc
# => 70: Khá
#=> 50: trung bình              
#< 50 :Yếu
scores = [95, 82, 67, 45, 88, 90, 50]
xuat_sac = []
kha = []
trung_binh = []
yeu = []
for diem in scores:
    if diem >= 90:
        xuat_sac.append(diem)
    elif diem >= 70:
        kha.append(diem)
    elif diem >= 50:
        trung_binh.append(diem)
    else:
        yeu.append(diem)

print("Xuat sac:", xuat_sac)
print("Kha:", kha)
print("Trung binh:", trung_binh)
print("Yeu:", yeu)
# 4. In ra bảng cửu chương 2 & 3
for number in [2,3]:
    for i in range (1, 11):
        print(f"{number} x {i} = {number*i}")
# Bài tập chung
#1. Tìm kiếm sản phẩm trong list sản phẩm sau:
products = ["iPhone 13", "Samsung Galaxy", "MacBook Pro 16 inch", "Oppo Reno"]

#Viết chương trình duyệt danh sách và kiểm tra xem "MacBook Pro 16 inch" có tồn tại không.
#Nếu có → in "Đã tìm thấy sản phẩm" và dừng vòng lặp (break).
#Nếu không → in "Không tìm thấy sản phẩm".
product_find = "MacBook Pro 16 inch"
for product in products:
    if (product == product_find):
        print("Đã tìm thấy sản phẩm")
        break
    else:
        print("Không tìm thấy sản phẩm")
# 2. Cho list số sau
numbers = [2, 5, 8, 11, 14, 17, 20]

#In ra tất cả số trong list.
print(numbers)

#In ra số chẵn trong list.
for number in numbers:
    if (number % 2 == 0):
        print(number)
        
#Tính tổng tất cả số trong list.
print(sum(numbers))

#In ra bảng cửu chương của từng số trong list (gợi ý: dùng for i in range(1, 11):) (bài tập nâng cao dùng for trong for, có thể làm hoặc không)
for number in numbers:
    for i in range (1,11):
        print(f"{number} x {i} = {number*i}")