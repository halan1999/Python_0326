import openpyxl, json


 # Create a list
list_data = []
list_data2 = []

try:

    wb = openpyxl.load_workbook("./BT_Day06/data/sinhvien.xlsx")
    sheet = wb["Sheet1"]


    for row in sheet.iter_rows(min_row=2, values_only=True):
        id, name, score, level = row

        if (score >= 8):
            print(f"ID: {id} - Name: {name} Score: {score} , Level : {level}" )

            # Create a dictionary
            data = {
                "username": name,
                "score": score,
                "level": level
            }

            # Append a dictionary into a list
            list_data.append(data)
        elif (6<= score <8):
             # Create a dictionary
            data2= {
                "username": name,
                "score": score,
                "level": "Good Student"
            }

            # Append a dictionary into a list
            list_data2.append(data2)


        
        

    # Add data to json file
    with open("./BT_Day06/data/report.json", "w", encoding="utf-8") as f:
        json.dump(list_data, f, ensure_ascii=False, indent=2)

    # Add data to json file
    with open("./BT_Day06/data/report2.json", "w", encoding="utf-8") as f:
        json.dump(list_data2, f, ensure_ascii=False, indent=2)

except Exception as e:
    print(e)
