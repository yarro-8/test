text = input('Введите текст: ')

punctuation = '.,!?;:()[]{}<>\"~@#$%^&*_=+-|\\/'
for i in punctuation:
    text = text.replace(i, '')
words = text.split()

numbers = list(filter(lambda word: word.isdigit(), words))

index = []
for j in range(len(numbers)):
    index.append(j)

counts = []
for num in numbers:
    counts.append(numbers.count(num))

print(list(zip(index, numbers, counts)))