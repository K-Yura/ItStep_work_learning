# Завдання 2
# Користувач вводить слова через пропуск. Добавте до
# кожного слова @gmail.com та виведіть новий список
# слів.
# Виправіть помилку в коді
# words = input("Введіть слова через пробіл: ")
#
# emails = []
#
# for word in words:
#     email = word.append("@gmail.com")
#     emails.append(email)
#
# for email in range(len(emails)):
#     print(email)

words = input("Введіть слова через пробіл: ").split()

emails = []

for word in words:
    email = word + "@gmail.com"
    emails.append(email)

for email in emails:
    print(email)
