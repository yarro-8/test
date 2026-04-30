import re

def found_dates(text):
    pattern = r'\b\d{2}\.\d{2}\.\d{4}\b'
    dates = re.findall(pattern, text)
    return dates

text = "Сегодня 25.04.2024, а завтра будет 26.04.2024."
print(found_dates(text))