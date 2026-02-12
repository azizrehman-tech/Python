# import time
# import threading

# def name_(name):
#     for i in range(3):
#         print(f"Name is {name}")
#         time.sleep(1)
    

# name="Aziz"
# t1=threading.Thread(target=name_,args=(name,))
# t2=threading.Thread(target=name_,args=(name,))
# t3=threading.Thread(target=name_,args=(name,))
# t1.start()
# t2.start()
# t3.start()
# t1.join()
# t2.join()
# t3.join()
# import time,threading
# def download(file_id):
#     print(f"printing the download {file_id}")
#     time.sleep(2)
#     print(f"Finished the file:{file_id}")
# threads = []
# start = time.time()

# for i in range(5):
#     t = threading.Thread(target=download, args=(i,))
#     t.start()
#     threads.append(t)

# for t in threads:
#     t.join()

# end = time.time()
# print("Threaded time:", end - start)

import time
import threading
counter=0
def counter_():
    global counter
    for i in range(1000):
        with lock:
            counter+=1

lock=threading.Lock()
threads=[threading.Thread(target=counter_) for i in range(5)]
[t.start() for t in threads]
[t.join() for t in threads]
print("final Counter:", counter)

