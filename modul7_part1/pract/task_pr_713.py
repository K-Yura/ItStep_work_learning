# Завдання 3
# Напишіть функцію, яка просить користувача ввести
# додатнє число(вік, вартість тощо). Якщо користувач
# вводить від’ємне число, то продовжувати запитувати
# Параметри: текст підказки(можете використати його у
# функції input)
# Результат: число, додатнє число, яке ввів користувач
# Є код, який використовує цю функцію, використайте
# його для перевірки
# def get_positive_number(prompt):
#     # TODO: код функції
#     pass
#
#
# age = get_positive_number("Введіть ваш вік: ")
# print("Ваш вік:", age)


def get_positive_number(prompt):
    number = int(input(prompt))

    while number <= 0:
        number = int(input(prompt))

    return number


age = get_positive_number("Введіть ваш вік: ")
print("Ваш вік:", age)
