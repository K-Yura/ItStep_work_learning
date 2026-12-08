# Завдання 1
# Напишіть гру «Wordy». Є загадане комп’ютером
# слово з 5-ти літер, здача користувача вгадати його.
# Користувач по черзі вводить свої варіанти відповіді
# після чого показується статистика:
# ● скільки літер правильні і стоять в правильному
# місці
# ● скільки літер правильні, але стоять в
# неправильному місці
# Гра продовжується поки користувач не вгадає слово,
# або не введе END(в цьому випадку показати загадане
# слово.

import random

WORD_1 = "кавун"
WORD_2 = "слива"
WORD_3 = "лимон"
WORD_4 = "книга"
WORD_5 = "екран"

words = [WORD_1, WORD_2, WORD_3, WORD_4, WORD_5]

secret_word = random.choice(words)

opened = ["❌"] * len(secret_word)

print("*" * 5 + " ГРА " + "*" * 5)
print("Вгадайте слово!")
print("*" * 15)

while True:
    for letter in opened:
        print(letter.upper(), end=" ")
    print("\n" + "*" * 15)

    guess = input("Ваш варіант: ").lower()

    if guess.upper() == "END":
        print("Гру завершено.")
        print("Загадане слово:", secret_word.upper())
        break

    if len(guess) != len(secret_word):
        print("Невірна довжина слова!")
        continue

    correct_place = 0
    correct_wrong_place = 0

    for i in range(len(secret_word)):
        if guess[i] == secret_word[i]:
            correct_place += 1
            opened[i] = secret_word[i]

    for letter in guess:
        if letter in secret_word:
            correct_wrong_place += 1

    correct_wrong_place -= correct_place

    print("Правильних літер на правильному місці:", correct_place)
    print("Правильних літер не на своєму місці:", correct_wrong_place)

    if guess == secret_word:
        for letter in secret_word:
            print(letter.upper(), end=" ")
        print("\n" + "*" * 15)

        print("Вітаю! Ви вгадали слово👍!")
        break
