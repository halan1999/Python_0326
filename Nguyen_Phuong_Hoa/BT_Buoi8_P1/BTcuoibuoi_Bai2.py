class Calculator:
        # def __init__(self):
        #      pass
        def add(self, a, b):
            return a + b
        def subtract(self, a, b):
            return a - b
        def multiply(self, a, b):
            return a*b
        def divide(self, a, b):
            if b == 0:
                raise ZeroDivisionError("Don't divide by 0")
            else:
                 return a/b
            
try:
    Cal = Calculator()
    print(f"Tong: {Cal.add(5,4)}")
    print(f"Hieu: {Cal.subtract(6,2)}")
    print(f"Tich: {Cal.multiply(5,2)}")
    print(f"Thuong: {Cal.divide(4,5)}")
except ZeroDivisionError as e:
     print(e)
finally:
     print("End program")