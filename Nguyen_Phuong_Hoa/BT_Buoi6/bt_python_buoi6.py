# Viết chương trình Python để:

# Đọc dữ liệu từ file students.xlsx.

# Lưu dữ liệu vào list of dict trong Python.

# Ghi dữ liệu này ra file report.json theo format JSON, giữ nguyên tiếng Việt.
import openpyxl,json
try:
    wookbook = openpyxl.load_workbook("BT_Buoi6/data/students.xlsx")
    sheet = wookbook.active
    students_list = []
    for row in sheet.iter_rows(min_row= 2, values_only= True):
        ID, Hoten, Diem, Xeploai = row
        # print(f"ID: {ID},Ho ten: {Hoten}, Diem: {Diem}, Xep loai: {Xeploai}")
        data = {
        "ID": ID,
        "Họ và tên": Hoten,
        "Điểm": Diem,
        "Xếp loại": Xeploai
        }
        students_list.append(data)
    with open ("BT_Buoi6/data/report.json", "w", encoding= "utf-8") as file:
     json.dump(students_list, file, ensure_ascii=False, indent=4)
except FileNotFoundError:
    print("Khong tim thay file students")
except Exception as e:
    print(e)

