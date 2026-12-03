# Завдання 2
# Є список який потенційно містить номери
# банківських карток. Для кожного елемента списку:
# ● видаліть усі пробіли та дефіси
# ● якщо рядок складається не з цифр або містить не 16
# символів – видаліть
# ● створіть новий список куди добавте замасковані
# номери(лишаєте лише перші та останні 4 цифри а
# решту замінити на *, приклад 1234********7896

bad_passwords = [
    "1234 5678 9012 3456",
    " 4444-3333-2222-1111",
    "abcd efgh ijkl mnop",
    "000011112222333",
    "9999-8888-7777-6666",
    "1111 2222 3333 4444 extra",
    "5555-6666-7777-8888",
]

hidden_passwords = []

for password in bad_passwords:
    password = password.replace(" ", "")
    password = password.replace("-", "")

    if password.isdigit() and len(password) == 16:
        password = password[:4] + "********" + password[-4:]
        hidden_passwords.append(password)

for password in hidden_passwords:
    print(f'"{password}"')
