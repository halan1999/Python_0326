from model.dong_vat import DongVat


class Ga(DongVat): 
    def __init__(self):
        super().__init__()
        self._so_chan = 2

    def chay(self):
        super().chay()
        print(f"Toi co {self._so_chan} chan")