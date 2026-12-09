# Завдання 2
# Напишіть функцію, яка розраховує вартість доставки
# Параметри: вартість замовлення
# Логіка:
# ● якщо вартість замовлення більше 1000 грн –
# доставка безкоштовна
# ● якщо менше – доставка 80 грн
# Результат: число, вартість доставки
# Розставте рядки коду у правильному порядку
# # блок 1
# if order_price >= 1000:
#     result = 0
#
# # блок 2
# return result
#
# # блок 3
# delivery = calculate_delivery(1500)
# print(delivery)
#
# # блок 4
# def calculate_delivery(order_price):
#
# # блок 5
# else:
#     result = 80


def calculate_delivery(order_price):
    if order_price >= 1000:
        result = 0
    else:
        result = 80

    return result


delivery = calculate_delivery(1500)
print(delivery)
