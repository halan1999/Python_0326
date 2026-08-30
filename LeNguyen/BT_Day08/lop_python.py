from model.lop_hoc.hoc_sinh import HocSinh


hoc_sinh_1 = HocSinh(id = "SV001",ho_ten= "Nguyen Van A",diem= 8)
hoc_sinh_1.xep_loai_hoc_sinh()
hoc_sinh_1.display_info()
hoc_sinh_1.get_ho_ten()

hoc_sinh_2 = HocSinh(id = "SV002",ho_ten= "Lan", diem= 10)

hoc_sinh_1.display_lophoc()
hoc_sinh_2.display_lophoc()


HocSinh.change_lophoc("Lop hoc Playwright 3/2026")

hoc_sinh_1.display_lophoc()
hoc_sinh_2.display_lophoc()
