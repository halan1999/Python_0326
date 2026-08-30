# "Bài 1: Nhập số
# Viết chương trình yêu cầu người dùng nhập số.

# Nếu nhập đúng → in bình phương.

# Nếu nhập sai → in ""Sai định dạng""."

try:
    a = int(input("Input a number: "))
    print(a*a)

except Exception as e:
    print("Please input a number")


# "Bài 2: File
# Đọc file data.txt.

# Nếu file tồn tại → in nội dung.

# Nếu không → in ""File không tồn tại"".

# Luôn in ""Kết thúc chương trình""."

try:
    print(open("data.txt").read())
except FileNotFoundError:
    print("File không tồn tại")
finally:
    print("Kết thúc chương trình")

# "Bài tập 3: Xử lý ValueError và lỗi logic với raise
# Bài toán: Viết một chương trình yêu cầu người dùng nhập vào năm sinh và tính tuổi của họ. Chương trình phải xử lý được các trường hợp nhập sai.

# Yêu cầu:
# Sử dụng khối try-except để bắt lỗi ValueError nếu người dùng nhập vào chữ thay vì số.
# Sau khi chuyển đổi thành số thành công, hãy kiểm tra xem năm sinh có hợp lệ hay không (ví dụ: không được lớn hơn năm hiện tại).
# Nếu năm sinh không hợp lệ, hãy dùng raise ValueError để chủ động tạo ra một lỗi với thông báo ""Năm sinh không thể lớn hơn năm hiện tại.""
# Sử dụng khối else để in ra tuổi của người dùng chỉ khi mọi thứ đều hợp lệ."
nam_hien_tai = 2026

try:
    nam_sinh = int(input("Nhập năm sinh của bạn: "))   
    if nam_sinh > nam_hien_tai:
        raise ValueError("Năm sinh không thể lớn hơn năm hiện tại.")        
except ValueError as e:
    print(f"Error: {e}")    
else:
    tuoi = nam_hien_tai - nam_sinh
    print(f"Tuổi của bạn là: {tuoi}")