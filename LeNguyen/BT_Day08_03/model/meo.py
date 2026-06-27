from model.dong_vat import DongVat

class Meo(DongVat):
    def __init__(self):
        super().__init__()

    def __str__(self):
        # return super().__str__()
        return "Toi la con meo"
    
    def chay(self):
        # raise NotImplementedError
        # Call parent's method
        super().chay()
        print(f"Toi chay bang {self.so_chan}")
    
    def an(self):
        # raise NotImplementedError
        print(f"Khi an toi thuong quay duoi {self.duoi}")
    
    def ngu(self):
        # raise NotImplementedError
        print(f"Toi chi ngu ban ngay")
    
    def choi(self):
        # raise NotImplementedError
        print(f"Toi thich choi voi bong")