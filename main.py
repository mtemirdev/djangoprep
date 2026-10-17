# ex 1
# bill = 1200
# tip_percent = 15

# tip = bill * tip_percent / 100
# total = bill + tip

# print("Сумма чаевых:", tip)
# print("Итого к оплате:", total)

# ex 2
# sentence = "python это простой и мощный язык программирования"

# words = sentence.split()
# count = len(words)

# print("Количество слов:", count)

# ex 3
# numbers = [3, 5, 3, 7, 9, 5, 1, 7, 3]

# unique = []
# for n in numbers:
#     if n not in unique:
#         unique.append(n)

# print("Уникальные значения:", unique)
# print("Количество уникальных:", len(unique))

# ex 4
# employee = {"name": "Жамиля", "position": "менеджер", "salary": 45000}

# print("Данные сотрудника:")
# for key, value in employee.items():
#     print(key, ":", value)

# employee["salary"] = 48000

# print("Обновлённые данные:")
# for key, value in employee.items():
#     print(key, ":", value)

# ex 5
# def filter_free_rooms(rooms):
#     free = []
#     for room in rooms:
#         if room["is_free"]:
#             free.append(room["number"])
#     return free


# rooms = [{"number": 101, "is_free": True}, {"number": 102, "is_free": False}, {"number": 103, "is_free": True}]

# print(filter_free_rooms(rooms))
