import os
import random
import csv

def get_names(file_name:str)->list[str]:
    """
    傳入檔案名稱,讀取assets內的txt,並且轉換txt成為list,並傳出
    """

    current_dir = os.path.dirname(os.path.abspath(__file__))
    file_path = os.path.join(current_dir, 'assets', file_name)

    with open(file_path, encoding='utf-8') as file:
        content = file.read()

    return content.strip().split('\n')

def get_scores(names:list[str],num:int=10)->list[dict]:
    if num > len(names):
        raise ValueError("取樣數量大於名單數量")
    stu_names = random.sample(names, num)
    scores = []
    CHINESE_MIN, CHINESE_MAX = 50, 88
    ENGLISH_MIN, ENGLISH_MAX = 1, 92
    MATH_MIN, MATH_MAX = 0, 100
    for name in stu_names:
        info = {
            "姓名": name,
            "國文": random.randint(CHINESE_MIN, CHINESE_MAX),
            "英文": random.randint(ENGLISH_MIN, ENGLISH_MAX),
            "數學": random.randint(MATH_MIN, MATH_MAX)
        }
        scores.append(info)
    return scores

fieldnames = ["姓名", "國文", "英文", "數學"]

def save_csv(students: list[dict[str, int | str]], filename: str) -> None:
    fieldnames = list(students[0].keys())
    current_dir = os.path.dirname(os.path.abspath(__file__))
    file_path = os.path.join(current_dir, 'assets', filename)

    with open(file_path, 'w', newline='', encoding='utf-8') as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        for d in students:
            writer.writerow(d)

def main():
    names: list[str] = get_names("names.txt")
    while True:
        try:
            num: int = int(input("請輸入學生數量:"))
            break
        except ValueError:
            print("請輸入有效的數字！")
    students: list[dict] = get_scores(names, num=num)
    save_csv(students, 'student.csv')

if __name__=='__main__':
    main()
