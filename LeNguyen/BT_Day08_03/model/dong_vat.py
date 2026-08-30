from abc import ABC, abstractmethod

class DongVat(ABC):
    def __init__(self):
        # protected variable
        self.so_chan = 4
        self.duoi = "dai"       
        
    def display(self):
        print("Hello world")

    @abstractmethod
    def chay(self):
        print("Toi dang chay")
        
    
    @abstractmethod
    def an(self):
        pass

    @abstractmethod
    def ngu(self):
        pass

    @abstractmethod
    def choi(self):
        pass

    