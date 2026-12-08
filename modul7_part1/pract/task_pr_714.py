# Завдання 4
# Використовуючи функції з завдання 2 та завдання 3,
# напишіть таку програму
# Користувач вводить вартість замовлення(якщо число
# від’ємне, то запитати ще раз)
# Виведіть ціну доставки та загальну ціну до сплати


def delivery(order_price):
    if order_price >= 1000:
        result = 0
    else:
        result = 80

    return result


def get_positive_number(prompt):
    number = int(input(prompt))

    while number <= 0:
        number = int(input(prompt))

    return number


order_price = get_positive_number("Введіть вартість замовлення: ")

delivery_price = delivery(order_price)

total_price = order_price + delivery_price

print("Вартість доставки:", delivery_price)
print("До сплати:", total_price)
