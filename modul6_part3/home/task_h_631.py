# Завдання 1
# Ви з другом йдете до магазину за покупками. Кожен із
# вас має власний список товарів, які потрібно придбати.
# Деякі товари можуть повторюватися в обох списках.
# Посилання на списки товарів. На їх основі створіть
# нові списки:
# ● Усі товари з обох списків (об'єднайте списки).
# ● Усі товари з обох списків, але без повторень.
# ● Товари, які є в обох списках.
# ● Товари, які є у вашому списку, але відсутні у списку
# друга.
# my_list = ["хліб", "молоко", "яйця", "сир", "яблука"]
# friend_list = ["молоко", "банани", "яйця", "сік", "печиво"]

my_list = ["хліб", "молоко", "яйця", "сир", "яблука"]
friend_list = ["молоко", "банани", "яйця", "сік", "печиво"]

all_products = my_list + friend_list

unique_products = []

for product in all_products:
    if product not in unique_products:
        unique_products.append(product)

common_products = []

for product in my_list:
    if product in friend_list:
        common_products.append(product)

my_products = []

for product in my_list:
    if product not in friend_list:
        my_products.append(product)

print("Усі товари з обох списків:", ", ".join(all_products) + ".")
print("Усі товари з обох списків без повторень:", ", ".join(unique_products) + ".")
print("Товари, які є в обох списках:", ", ".join(common_products) + ".")
print("Товари які присутні тільки у моєму списку:", ", ".join(my_products) + ".")
