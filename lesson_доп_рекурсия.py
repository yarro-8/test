# возведение в степень
# number = int(input())
# poww = int(input())
# num = 1
# for _ in range(poww):
#     num *= number
'''
def num_pow(a, b):
    if b == 0:
        return 1
    return a*num_pow(a, b-1)

number = int(input())
poww = int(input())
print(num_pow(number, poww))
'''
# написать рекурсивную функцию, которая возвращает длину строки

string = 'hello'
count = 0
'''
for _ in string:
    count += 1
print(count)
'''

while string != '':
    count += 1
    print(string)
    string = string[1:]
    
print(count)

string = 'hello'
def myLen(s):
    if s == '':
        return 0
    return 1 + myLen(s[1:])

print(myLen(string))