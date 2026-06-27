from abc import ABC

class DongVat(ABC):
    def __init__(self):
        # protected variable
        self.so_chan = 4
        self.duoi = "dai"
        
        pass

    def chay(self):
        print("Toi dang chay")
        
    
    def ngu(self):
        print("Toi dang ngu")

    