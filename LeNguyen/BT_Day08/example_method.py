list_score = [8.5, 9, 6, 7.5]

# Condition
# Xuat sac: > 9
# Gioi: 8 < 9
# Kha: 7 - 8
# TB < 7

def is_rank_in_89(score):
    if score >=8 and score < 9:
        result = True
    else:
        result = False
    return result


for score in list_score:
    if is_rank_in_89(score):
        print(f"Hoc sinh gioi co diem trong list la: {score}")
        break
    else:
        print("Khong co hoc sinh gioi nao trong list")
    


