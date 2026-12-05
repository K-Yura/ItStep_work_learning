# Завдання 3
# Проводиться опитування. Користувачі можуть дати 5
# варіантів відповіді:
# ● негативно
# ● скоріше негативно
# ● нейтрально
# ● скоріше позитивно
# ● позитивно
# Створіть 2 списки: з варіантами відповідями та
# кількостями відповідей на кожен варіант.
# Користувач вводить варіанти відповідей, поки не
# введе END
# Після чого виведіть статистику скільки людей як саме
# відповіли у форматі:
# 10 – негативно
# 27 – скоріше негативно

ANSWER_OPTION_1 = "негативно"
ANSWER_OPTION_2 = "скоріше негативно"
ANSWER_OPTION_3 = "нейтрально"
ANSWER_OPTION_4 = "скоріше позитивно"
ANSWER_OPTION_5 = "позитивно"

answers = [
    ANSWER_OPTION_1,
    ANSWER_OPTION_2,
    ANSWER_OPTION_3,
    ANSWER_OPTION_4,
    ANSWER_OPTION_5,
]

counts = [0, 0, 0, 0, 0]

while True:
    print("*" * 35)
    print("ВАРІАНТИ ВІДПОВІДЕЙ ОПИТУВАННЯ")
    print(f'"{ANSWER_OPTION_1}" - надрукуйте, або введіть 1')
    print(f'"{ANSWER_OPTION_2}" - надрукуйте, або введіть 2')
    print(f'"{ANSWER_OPTION_3}" - надрукуйте, або введіть 3')
    print(f'"{ANSWER_OPTION_4}" - надрукуйте, або введіть 4')
    print(f'"{ANSWER_OPTION_5}" - надрукуйте, або введіть 5')
    print("Для завершення введіть END")
    print("*" * 35)

    answer = input("Введіть відповідь: ").lower()

    if answer == "end":
        break

    if answer == "1":
        counts[0] += 1
    elif answer == "2":
        counts[1] += 1
    elif answer == "3":
        counts[2] += 1
    elif answer == "4":
        counts[3] += 1
    elif answer == "5":
        counts[4] += 1
    elif answer in answers:
        index = answers.index(answer)
        counts[index] += 1
    else:
        print("НЕВІРНО ВВЕДЕНА ВІДПОВІДЬ!")

print("*" * 35)
print("ПІДРАХУНОК ОПИТУВАННЯ")
print("Кількість", " " * 3, "Відповідь")
for i in range(len(answers)):
    if counts[i] > 0:
        print(" " * 3, counts[i], " " * 3, "-", " ", answers[i])
