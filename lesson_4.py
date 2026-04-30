contacts = {"Алиса": "+79257536628"}

person = {}
person['name'] = 'Роман'
person['age'] = 22
print(person['name'], person['age'])

person = dict(name='Олег', age=25)
print(person['age'], person['name'])

age = person.get('age', 'Возраст не найден')
print(age) #если не найдет такой ключ, то выведет Возраст не найден
keys = person.keys()
print(keys) #выведет все ключи
# прочитать про методы для словарей

person = dict(name='Олег', age=25)
for key, value in person.items():
    print(f"Ключ: {key}, Значение: {value}") #пройдется по всем ключам и значениям

# Кортежи - неизменяемые списки
my_tuple = 1,2,3, 'abc'
print(my_tuple)
s_tuple = (4,)
print(s_tuple)
value = my_tuple[0]
print(value)

new_tuple = my_tuple * 2
count = new_tuple.count(1) #возвращает количество вхождений значения в кортеж
print(count)