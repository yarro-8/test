while True:
    try:
        q = int(input("Введите количество покупок за месяц: "))
        if q > 0:
            break
        else:
            print("Введите не отрицательное значение")
    except ValueError:
        print("Введите целое число")
list = []
summa = 0
count = 0
for _ in range(q):
    count += 1
    text = input(f"Введите наименование {count} продукта: ")
    while True:
        try:
            num = float(input(f"Введите сумму {count}-й покупки: "))
            if num > 0:
                break
            else:
                print("Введите неотрицательно значение")
        except ValueError:
            print("Введите целое число")
    summa += num
    list.append(text)
    list.append(num)
print(f"За месяц сделано покупок на {summa} руб. Список покупок: {list}")