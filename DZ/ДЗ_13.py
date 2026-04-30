from collections import defaultdict

def group_words_by_length(words):
    dd = defaultdict(list)
    for word in words:
        dd[len(word)].append(word)
    return dict(dd)

words = ['один', 'два', 'три', 'четыре', 'пять']
print(group_words_by_length(words))