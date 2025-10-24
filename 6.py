#Задание 6. Проверка существования ключа
#Создай словарь.
#Попроси пользователя ввести ключ и проверь, есть ли он в словаре.
#Выведи результат True или False.

my_dict = {
    "name": "Ku4eraviy",
    "age": 20,
    "city": "Belorechensk"
}

user_key = input("Введите ключ: ")
print(user_key in my_dict)