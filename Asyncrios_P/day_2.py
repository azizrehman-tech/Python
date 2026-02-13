# import asyncio
# import time
# import aiohttp
# async def fetch_url(session,url):
#     async with session.get(url) as response:
#         print(f"Fetched {url} with status {response.status}")


# async def main():
#     urls= ["https://httpbin.org/delay/2"] * 3
#     async with aiohttp.ClientSession()as session:
#         tasks = [fetch_url(session,url) for url in urls]
#         await asyncio.gather(*tasks)

# asyncio.run(main())


#thread pool executor example
# import asyncio
# import time
# from concurrent.futures import ThreadPoolExecutor

# def check_stock(item):
#     print(f"Checking {item} in store...")
#     time.sleep(3) # Blocking operation
#     return f"{item} stock: 42"

# async def main():
#     loop = asyncio.get_running_loop()
#     with ThreadPoolExecutor() as pool:
#         result = await loop.run_in_executor(pool, check_stock, "Masala chai")
#         print(result)

# asyncio.run(main())

# using process pool executor
# import asyncio
# from concurrent.futures import ProcessPoolExecutor

# def encrypt(data):
#     return f"🔒 {data[::-1]}"

# async def main():
#     loop = asyncio.get_running_loop()
#     with ProcessPoolExecutor() as pool:
#         result = await loop.run_in_executor(pool, encrypt, "credit_card_1234")
#         print(f"{result}")

# if __name__ == "__main__":
#     asyncio.run(main())

# understanding daemon threads 
# import asyncio
# import threading
# import time

# def background_worker():
#     while True:
#         time.sleep(1)
#         print(f"Logging the system health 🕰️")

# async def fetch_orders():
#     await asyncio.sleep(3)
#     print("🎁 order fetched")


# threading.Thread(target=background_worker, daemon=True).start()

# asyncio.run(fetch_orders())

# # daemon thread example
# import threading
# import time

# def monitor_tea_temp():
#     while True:
#         print(f"Monitoring tea temperature...")
#         time.sleep(2)

# t = threading.Thread(target=monitor_tea_temp, daemon=True)
# t.start()

# print("Main program done")

# non daemon thread example
# import threading
# import time

# def monitor_tea_temp():
#     while True:
#         print(f"Monitoring tea temperature...")
#         time.sleep(2)

# t = threading.Thread(target=monitor_tea_temp)
# t.start()

# print("Main program done")

#race condition example
# import threading

# chai_stock = 0

# def restock():
#     global chai_stock
#     for _ in range(100000):
#         chai_stock += 1

# threads = [ threading.Thread(target=restock) for _ in range(2)]

# for t in threads: t.start()
# for t in threads: t.join()

# print("Chai stock: ", chai_stock)

#deadlock example
import threading

lock_a = threading.Lock()
lock_b = threading.Lock()


def task1():
    with lock_a:
        print("Task 1 acquired lock a")
        with lock_b:
            print("Task 1 acquired lock b")

def task2():
    with lock_b:
        print("Task 2 acquired lock b")
        with lock_a:
            print("Task 2 acquired lock a")

t1 = threading.Thread(target=task1)
t2 = threading.Thread(target=task2)

t1.start()
t2.start()