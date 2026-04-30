text_1, text_2 = input("Введите первый текст: "), input("Введите второй текст: ")
words_1, words_2 = set(text_1.lower().split()), set(text_2.lower().split())
common = words_1 & words_2
uniq_1 = words_1 - words_2
uniq_2 = words_2.difference(words_1)

print(f'Общие слова в первом и втором тексте: {common}')
print(f'Слова, содержащиеся только в первом тексте: {uniq_1}')
print(f'Слова, содержащиеся только во втором тексте: {uniq_2}')