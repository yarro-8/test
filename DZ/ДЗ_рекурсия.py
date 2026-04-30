def is_balanced(string):
    if not string:
        return True
    if len(string) == 1 or string[0] not in '({[':
        return False
    for pair in ['()', '[]', '{}']:
        if pair in string:
            new_string = string.replace(pair, '')
            return is_balanced(new_string)
        
string = input('Введите скобки: ')
print(is_balanced(string))