users = {
    "lera": {"password": "bebe12", "marks": [4, 6, 7, 8]},
    "makar": {"password": "muma16", "marks": [2, 8, 3, 3]},
    "tania": {"password": "yo92uu", "marks": [9, 11, 7, 9]},
    "katia": {"password": "enig30", "marks": [10, 10, 12]},
    "bob": {"password": "demon52", "marks": []},
    "lew": {"password": "ff", "marks": [5, 2]}
}
#print(users["makar"]["marks"])

#print(len(users))

users["lew"]["marks"].append(4)
#print(users["lew"]["marks"])
#print(len(users))



login = input("Логін: ").strip().lower()
password = input("Пароль: ")
record = users.get(login)

allowed = record is not None and record["password"] == password


def count_marks(marks):
    good = 0
    low = 0
    for mark in marks:
        if 5 <= mark <= 12:
            good += 1
        elif 1 <= mark <= 4:
            low += 1
        else:
            raise ValueError("Оцінка поза шкалою")
    return good, low

if allowed:
    marks = record["marks"]
    print("Оцінки:", *marks)

    good, low = count_marks(marks)
    print("Задовільні (5–12):", good)
    print("Незадовільні (1–4):", low)
else:
    print("Не вдалося увійти.")



