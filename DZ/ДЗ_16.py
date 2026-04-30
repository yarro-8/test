import asyncio
import time

async def send_email(recipient, delay):
    start_time = time.time()
    print(f"{time.strftime('%H:%M:%S')} Начинаю отправку письма для {recipient}...")
    await asyncio.sleep(delay)
    end_time = time.time()
    print(f"{time.strftime('%H:%M:%S')} Письмо для {recipient} отправлено!")
    
async def main():
    users = [("Ярослав", 5), ("Даниил", 7), ("Владимир", 3)]
    tasks = []
    for recipient, delay in users:
        task = asyncio.create_task(send_email(recipient, delay))
        tasks.append(task)
    await asyncio.gather(*tasks)

asyncio.run(main())