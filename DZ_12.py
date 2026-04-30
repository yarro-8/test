def count_vowels(sentence):
    vowels = ['a', 'e', 'i', 'o', 'u']
    count = 0
    for letter in sentence.lower():
        if letter in vowels:
            count += 1
    return count

def test_count_vowels():
    assert count_vowels('apple') == 2
    assert count_vowels('man') == 1
    assert count_vowels('pleasure') == 4

def test_count_vowels_only_consonants():
    assert count_vowels("bcdfg") == 0
    assert count_vowels("hpljknm") == 0
    assert count_vowels("qwrtzplm") == 0

def test_count_vowels_empty_string():
    assert count_vowels("") == 0

def test_count_vowels_with_numbers():
    assert count_vowels("player 123") == 2
    assert count_vowels("456") == 0
