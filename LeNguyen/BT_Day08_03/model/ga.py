from model.dong_vat import DongVat

class Ga(DongVat):
    def __init__(self):
        # super().__init__()
        self.so_chan = 2
        self.duoi = "long muot"

    def __str__(self):
        # return super().__str__()
        return "Toi la con ga"

    def chay(self):
        print(f"Toi chay bang {self.so_chan}")

    def an(self):
        # raise NotImplementedError
        print(f"Khi an toi chi mo thoi")
    
    def ngu(self):
        # raise NotImplementedError
        print(f"Toi chi ngu tu luch chieu toi ")
    
    def choi(self):
        # raise NotImplementedError
        print(f"Toi ko thich choi ")