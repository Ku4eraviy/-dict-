#Задание 5. Удаление пары
#Удалите пару из словаря с помощью del или метода pop().
#Выведи итоговый словарь.

my_dict = {
    "name": "Ku4eraviy",
    "age": 20,
    "city": "Belorechensk"
}

my_dict.pop("city")
print(my_dict)