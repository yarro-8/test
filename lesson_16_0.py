"""АСИНХРОННОЕ ПРОГРАММИРОВАНИЕ"""

"""import asyncio

async def task1():
    print('Task1 Start')
    await asyncio.sleep(3) #приостанавливаем выполнение функции на три секунды
    print('task1 end')

async def task2():
    print('Task2 Start')
    await asyncio.sleep(1)
    print('task2 end')

async def main():
    t1 = asyncio.create_task(task1())
    t2 = asyncio.create_task(task2())
    await t1
    await t2

asyncio.run(main())"""

"""import asyncio
import time
import aiohttp

urls = [
    'https://www.youtube.com',
    'https://music.yandex.ru',
    'https://github.com'
]

async def fetch(session, url):
    async with session.get(url) as response:
        text = await response.text()
        print(f'{url} -> {len(text)} символов')
        return len(text)

async def main():
    async with aiohttp.ClientSession() as session:
        tasks = [fetch(session, url) for url in urls]
        results = await asyncio.gather(*tasks)
        print(f'Сумма символов: {sum(results)}')

start = time.time()
asyncio.run(main())
end = time.time()
print(f'Время выполнения: {round(end-start,2)}, сек')"""