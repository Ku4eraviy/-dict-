#Задание 10. Подсчёт элементов
#Создай словарь с числовыми значениями.
#Вычисли сумму всех значений и выведи результат.

my_dict = {
    "number1" : 1,
    "number2" : 2,
    "number3" : 3
}

result = 0
for value in my_dict.values():
    result += value
print(result)