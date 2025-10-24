#Задание 7. Перебор ключей и значений
#Создай словарь.
#С помощью цикла for выведи все ключи, затем все значения.
#Также выведи пары “ключ: значение”.

my_dict = {
    "name": "Ku4eraviy",
    "age": 20,
    "city": "Belorechensk"
}
for key in my_dict.keys():
    print(key)

for value in my_dict.values():
    print(value)

for key, value in my_dict.items():
    print(f"{key}: {value}")