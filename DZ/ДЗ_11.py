
def is_balanced(string):
    if not string:
        return True
    brackets = '({['
    if len(string) == 1 or string[0] not in brackets:
        return False
    

print(is_balanced("()"))