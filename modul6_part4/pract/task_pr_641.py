# Завдання 1
# Створіть список кольорів [“black”, “yellow”, “blue”]
# ● Виведіть усі кольори(через цикл)
# ● Виведіть кольори які починаються на b
# ● Виведіть кольори де більше 5-ти літер
# ● Добавте кольори red, green, purple
# ● Зробіть усі слова в списку upper
# ● Видаліть blue
# ● Відсортуйте список в алфавітному порядку
# ● У списку що вийшов виведіть елементи у форматі:
# ○ 1. колір
# ○ 2. колір

colors = ["black", "yellow", "blue"]

print("Список кольорів:")
for color in colors:
    print(color)

print('Починаються на "b":')
for color in colors:
    if color[0] == "b":
        print(color)

print("Кольори, де в назві Більше 5 літер:")
for color in colors:
    if len(color) > 5:
        print(color)

colors.append("red")
colors.append("green")
colors.append("purple")

for i in range(len(colors)):
    colors[i] = colors[i].upper()

colors.remove("BLUE")

colors.sort()

print("Відсортований список:")
for i in range(len(colors)):
    print(f"{i + 1}. {colors[i]}")
