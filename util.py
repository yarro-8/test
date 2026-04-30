def calc():
    first = float(input('Введите первое число: '))
    second = float(input('Введите второе число: '))
    oper = input('Введите оператор:')
    if oper == "-":
        return first-second
    elif oper == "+":
        return first+second
    elif oper == "*":
        return first*second
    elif oper == "/":
        if second == 0:
            print('Ошибка! Деление на 0')
        else:
            return first/second
    else:
        print('Введите корректный оператор')

itog = calc()
print(itog)