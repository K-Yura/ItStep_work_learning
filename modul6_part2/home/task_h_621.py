# Завдання 1
# Користувач вводить слово та індекс. Замініть символ під
# цим індексом на *. Скористайтесь зрізами
# Приклади:
# hello 1 – h*llo
# hello 2 – he*lo

word = input("Введіть слово: ")
index = int(input("Введіть індекс: "))

if 0 <= index < len(word):
    left = word[:index]
    right = word[index + 1 :]

    print(left + "*" + right)
else:
    print("Невірний індекс")
