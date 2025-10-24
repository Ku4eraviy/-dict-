#адание 8. Объединение словарей
#Создай два словаря.
#Объедини их с помощью метода update() и выведи результат.

my_dict1 = {
    "name": "Ku4eraviy",
    "age": 20,
    "city": "Belorechensk"
}

my_dict2 = {
    "name1": "Neo",
    "age1": 19,
    "city1": "Belorechensk"
}

my_dict1.update(my_dict2)
print(my_dict1)
