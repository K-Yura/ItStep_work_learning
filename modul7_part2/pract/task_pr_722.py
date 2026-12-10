# Завдання 2
# Напишіть функцію, яка повертає список тих імен, які
# починаються на певну літеру
# Параметри:
# ● list – список всіх імен
# ● str – літера, може бути малою
# Результат: list – список імен, які починаються на
# потрібну літеру
# Виправіть помилку в коді
# def find_names(names, letter):
#     correct_names = []
#
#     for name in range(len(names)):
#         if name[1] = letter:
#             correct_names.append(letter)
#
#     return names
#
#
# names = ["Анна", "Андрій", "Олег", "Олександр", "Марія", "Артем"]
# filtered_names = find_names("а", names)
#
# print(filtered_names)


def find_names(names, letter):
    correct_names = []

    for name in names:
        if name[0].lower() == letter.lower():
            correct_names.append(name)

    return correct_names


names = ["Анна", "Андрій", "Олег", "Олександр", "Марія", "Артем"]

filtered_names = find_names(names, "а")

print(filtered_names)
