class HocSinh:

    ten_lop_hoc = "Python 3/2026"

    def __init__(self, id: str, ho_ten: str, diem:float):
        self.id = id

        # Create private variable
        self.__ho_ten = ho_ten
        self.diem = diem
        self.xep_loai = None

    # def nhap_thong_tin(self, id, ho_ten, diem, xep_loai):
    #     self.id = id
    #     self.ho_ten = ho_ten
    #     self.diem = diem
    #     self.xep_loai = xep_loai

    def xep_loai_hoc_sinh(self):
        if self.diem > 9:
            self.xep_loai = "Xuat sac"
        elif self.diem >= 8 and self.diem <= 9:
            self.xep_loai = "Gioi"
        elif self.diem >= 7 and self.diem < 8:
            self.xep_loai = "Kha"
        else:
            self.xep_loai = "Trung binh"

    def get_ho_ten(self):
        return self.__ho_ten
    
    def display_info(self):
        print(f"Hoc sinh {self.__ho_ten} co diem {self.diem} va xep loai {self.xep_loai}")

    def display_lophoc(self):
        print(HocSinh.ten_lop_hoc)

    @classmethod
    def change_lophoc(cls, lop_hoc_moi: str):
        cls.ten_lop_hoc = lop_hoc_moi

hoc_sinh_1 = HocSinh(id = "SV001",ho_ten= "Nguyen Van A",diem= 8)
hoc_sinh_1.xep_loai_hoc_sinh()
# print(hoc_sinh_1.ho_ten)
print(f"Hoc sinh {hoc_sinh_1.get_ho_ten()} co diem {hoc_sinh_1.diem} va xep loai {hoc_sinh_1.xep_loai}")