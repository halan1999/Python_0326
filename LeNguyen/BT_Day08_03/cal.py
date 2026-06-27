class Cal:

    def __init__(self):
        self.info = "Casio"

    # Create a method 
    def intro(self):
        print("I'm a calculator")

    @staticmethod
    def add(a: int, b: int):
        return a + b
    
    @staticmethod
    def subtract(a: int, b: int):
        return a - b
    
    @staticmethod
    def multiply(a: int, b: int):
        return a * b
    
    @staticmethod
    def devide(a: int, b: int):
        try:
            return a / b
        except Exception as e:
            raise ValueError("Can not devide") 