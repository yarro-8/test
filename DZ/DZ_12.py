def count_vowels(sentence):
    vowels = ['a', 'e', 'i', 'o', 'u']
    count = 0
    for letter in sentence.lower():
        if letter in vowels:
            count += 1
    return count

def test_count_vowels(sentence):
    assert count_vowels('apple') == 2
    assert count_vowels('man') == 1
    assert count_vowels('pleasure') == 4

#python3 -m pytest/Users/yarro/Documents/Python/DZ/DZ_12.py