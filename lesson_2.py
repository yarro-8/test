"""1 шаг - запрос количества транзакций и проверка (должно быть число (не строка) не отрицательное) 
2 шаг - для каждой транзакции должен ввести сумму и на что потратил (описание) (должно быть число не отрицательное)
3 - вывод сообщения «Завершился ввод транзакции»"""

"""while True:
    try:
        num_of_trans = int(input("Введите количество транзакций: "))
        if num_of_trans > 0:
            break
        else:
            print("Значение отрицательное")
    except ValueError:
        print("Некорректный ввод")

for _ in range(num_of_trans):
    text = input("Введите описание транзакции: ")
    while True:
        try:
            num = float(input("Введите сумму: "))
            if num > 0:
                break
            else:
                print("Значение отрцательное")
        except ValueError:
            print("Некорректный ввод")
    print(f'Транзакция {text} произведена на сумму {num}')"""


# списки
my_list = []
my_list.append("abc")
my_list.append(12) #добавляет в список
my_list.remove(12) #удаляет из списка
# .append это Метод, который добавляет в конец списка
# почитать про срезы


while True:
    try:
        num_of_trans = int(input("Введите количество транзакций: "))
        if num_of_trans > 0:
            break
        else:
            print("Значение отрицательное")
    except ValueError:
        print("Некорректный ввод")
list = []
for _ in range(num_of_trans):
    text = input("Введите описание транзакции: ")
    while True:
        try:
            num = float(input("Введите сумму: "))
            if num > 0:
                break
            else:
                print("Значение отрцательное")
        except ValueError:
            print("Некорректный ввод")
    list.append(text)
    list.append(num)
print(list)