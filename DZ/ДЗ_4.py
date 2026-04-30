def new_gen(start, end):
    for i in range(start, end+1):
        if i % 2 == 0:
            yield i

while True:
    start = int(input('Введите наименьшее число: '))
    end = int(input('Введите наибольшее число: '))
    if start < end:
        for num in new_gen(start, end):
            print(num)
        break
    else:
        print(f'{start} больше, чем {end}! Введите корректные значения')