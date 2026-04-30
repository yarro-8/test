"""ПОТОКИ"""

"""import threading
import time

def print_numbers():
    for i in range(10):
        print(f"Число: {i}")
        time.sleep(1)

thread = threading.Thread(target=print_numbers)
print('Поток1 старт!')
thread.start()
thread.join() #ожидает пока поток завершится
print('Поток1 финиш!')"""

"""import threading
import queue

counter = 0
lock = threading.Lock()

def f(q):
    task = q.get()
    print(f'Task: {task}\n')
    global counter
    for _ in range(5_000):
        with lock:
            counter += 1
    q.task_done()

q = queue.Queue()
for i in range(5):
    q.put(f'Task {i}')

threads = [threading.Thread(target=f, args=(q,)) for _ in range(5)]

for th in threads:
    th.start()
for th in threads:
    th.join()

print(f'Counter value: {counter}')"""



"""ПРОЦЕССЫ (МНОГОЗАДАЧНОСТЬ, МУЛЬТИПРОЦЕССИНГ)"""

"""from multiprocessing import Process, Queue
import time

def producer(que):
    for i in range(5):
        print(f'отправитель отправляет: {i}')
        que.put(i)
        time.sleep(1)

def consumer(que):
    while True:
        item = que.get()
        if item == 'DONE':
            break
        print(f'Потребитель получил: {item}')


if __name__ == "__main__":
    que = Queue()
    producer_process = Process(target=producer, args=(que,))
    consumer_process = Process(target=consumer, args=(que,))
    producer_process.start()
    consumer_process.start()
    producer_process.join()
    que.put('DONE')
    consumer_process.join()
    print('Обмен данными завершен')"""


from multiprocessing import Pool
import time
import random

def sq(x):
    print(x**2)
    time.sleep(random.randint(3,5))
    return x**2

if __name__ == '__main__':
    with Pool(processes=3) as pool:
        numbers = [1,2,3,4,5,6,7,8]
        results = pool.map(sq, numbers)
    print(f'Квадраты чисел: {results}')
