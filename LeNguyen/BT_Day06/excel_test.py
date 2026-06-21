import openpyxl, json

try:

    wb = openpyxl.load_workbook("./data/Book.xlsx")

    sheet = wb["Sheet1"]

    # cell1 = sheet["B2"].value

    # print("Value name: ", cell1)

    # Create a list
    list_data = []

# iter_rows: ignore 1st row
    for row in sheet.iter_rows(min_row=2, values_only=True):
        id, username, password, result = row
        # print(f"Username: {username}, Password: {password}, Expected result: {result}")

        # Create a dictionary
        data = {
            "username": username,
            "password": password,
            "expected_result": result
        }

        # Append a dictionary into a list
        list_data.append(data)


    # Add data to json file
    with open("./data/new_data.json", "w", encoding="utf-8") as f:
        json.dump(list_data, f, ensure_ascii=False, indent=2)
          
except FileNotFoundError:
    print("File not found" )

except Exception as e:
    print("Error: ", e)

# print(list_data)

