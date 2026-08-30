# Bài 2: Máy tính đơn giản Viết một class Calculator.

# Không cần __init__ phức tạp.

# Phương thức add(a, b): Trả về tổng của a và b.

# Phương thức subtract(a, b): Trả về hiệu của a và b.

# Phương thức multiply(a, b): Trả về tích của a và b.

# Phương thức divide(a, b): Trả về thương của a và b. Dùng try-except để xử lý trường hợp b bằng 0.

class Cal:
    def add(a, b):
        return a + b
    
    def divide(a,b):
        try:
            return a/b
        except Exception as e:
            return e
        
        # if b == 0:
        #     raise ZeroDivisionError("Không thể chia cho 0")
        # else:
        #     return a / b
