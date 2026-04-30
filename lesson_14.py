"""match case"""

"""a = int(input('Введите число: '))

match a:
    case 400:
        print('Bad request')
    case 401:
        print('Unauthorized')
    case 404:
        print('Not found')"""

"""ЛОГИРОВАНИЕ"""
"""
import logging

logging.basicConfig(level=logging.DEBUG, 
                    format='%(asctime)s - %(levelname)s - %(message)s')

logging.debug('Это сообщение отладочного уровня')
logging.info('Это информационное сообщение о ходе выполнения программы')
logging.warning('Предупреждение')
logging.error('Сообщение об ошибке')
logging.critical('Критическая ошибка')

logger = logging.getLogger('example_logger')
logger.setLevel(logging.DEBUG)

log_file = logging.FileHandler('app.log')
log_file.setLevel(logging.ERROR)

formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
log_file.setFormatter(formatter)

logger.addHandler(log_file)

logger.debug('Сообщение debug')
logger.error('Error')"""

'''время'''
"""
from datetime import datetime, timedelta

now = datetime.now()
print(now)

custom_time = datetime(1995, 5, 25, 14, 46, 50)
print(custom_time)

date1 = datetime(2023, 4, 14)
date2 = datetime(2024, 4, 14)
print(date2 - date1)

today = datetime.today()
future = today + timedelta(8)
print(future)
"""

"""РЕГУЛЯРНЫЕ ВЫРАЖЕНИЯ"""
import re #regex
text = 'Сегодня 14 апреля 2026 года'
lst_text = text.split(' ')
a = list(filter(lambda x: x.isdigit(), lst_text))
print(a)
pattern = r'\d+'
matches = re.findall(pattern, text)
print(matches)

"""
a = input('Введите email: ')
pattern = r'[a-zA-Z0-9_+-=%]+@[a-zA-Z0-9_+-=%]+\.[a-z]{2,}'
if re.match(pattern, a):
    print('True')
else:
    print('False')


password = input('Задайте пароль: ')
pattern = r'^(!-_+=%$*[A-Z])(!-_+=%$*[a-z])(!-_+=%$*[0-9])(!-_+=%$*[a-zA-Z0-9]).{8,}$'
if re.match(pattern, password):
    print('True')
else:
    print('False')
    """