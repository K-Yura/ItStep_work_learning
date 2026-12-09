# Завдання 2
# Напишіть функцію, яка відображає пустий(лише межі)
# або заповнений квадрат.
# Параметри:
# ● int – довжина сторони
# ● str – символ для заповнення
# ● bool - логічна змінна(назвіть її is_full) чи квадрат має
# бути заповненим


def square(length, symbol, is_full):
    for i in range(length):
        if is_full:
            print((symbol + " ") * length)
        else:
            if i == 0 or i == length - 1:
                print((symbol + " ") * length)
            else:
                print(symbol + " " * (2 * length - 3) + symbol)


length = int(input("Введіть довжину сторони: "))
symbol = input("Введіть символ: ")
answer = input("Квадрат заповнений (введіть- так, або інше)?: ").lower()

if answer == "так":
    is_full = True
else:
    is_full = False

square(length, symbol, is_full)
