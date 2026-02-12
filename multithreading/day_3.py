# import time
# import threading
# import requests
# import os

# def download_url(url):
#     print(f"Starting downloading from {url}")
#     response=requests.get(url)
#     filename=url.split("/")[-1]+".img"
#     os.makedirs("download",exist_ok=True)
#     filepath = os.path.join("download", filename)
#     with open(filepath, "wb") as f:
#             f.write(response.content)
#     print(f"Finshed downloading from {url}, size:{len(response.content)} bytes")

# urls = [
#     "https://httpbin.org/image/jpeg",
#     "https://httpbin.org/image/png",
#     "https://httpbin.org/image/svg",
# ]

# start=time.time()
# threads=[]
# for url in urls:
#     t=threading.Thread(target=download_url,args=(url,))
#     t.start()
#     threads.append(t)
# for t in threads:
#     t.join()
# end=time.time()

# print(f"All downloads done in {end - start:.2f} seconds")

# import threading

# counter = 0
# lock = threading.Lock()

# def increament():
#     global counter
#     for _ in range(100000):
#         with lock:
#             counter += 1

# threads = [threading.Thread(target=increament) for _ in range(10)]
# [t.start() for t in threads]
# [t.join() for t in threads]

# print(f"Final counter: {counter}")

# import threading
# import time

# def cpu_heavy():
#     print(f"Crunching some numbers...")
#     total = 0
#     for i in range(10**7):
#         total += i
#     print("DONE ✅")

# start = time.time()
# threads = [threading.Thread(target=cpu_heavy) for _ in range(2)]
# [t.start() for t in threads]
# [t.join() for t in threads]

# print(f"Time taken: {time.time() - start:.2f} seconds")

from multiprocessing import Process
import time

# def cpu_heavy():
#     print(f"Crunching some numbers...")
#     total = 0
#     for i in range(10**9):
#         total += i
#     print("DONE ✅")

# if __name__ == "__main__":
#     start = time.time()
#     processes = [Process(target=cpu_heavy) for _ in range(2)]
#     [t.start() for t in processes]
#     [t.join() for t in processes]

#     print(f"Time taken: {time.time() - start:.2f} seconds")

# from multiprocessing import Process, Queue

# def prepare_chai(queue):
#     queue.put("Masala chai is ready")



# if __name__ == '__main__':
#     queue = Queue()

#     p = Process(target=prepare_chai, args=(queue,))
#     p.start()
#     p.join()
#     print(queue.get())

from multiprocessing import Process, Value

def increment(counter):
    for _ in range(100000):
        with counter.get_lock():
            counter.value += 1


if __name__ == "__main__":
    counter = Value('i', 0)
    processes = [Process(target=increment, args=(counter, )) for _ in range(4)]
    [p.start() for p in processes]
    [p.join() for p in processes]

    print("Final counter value: ",counter.value )