# import threading
# import time

# def brew_chai():
#     print(f"{threading.current_thread().name} starting brewing")
#     count=0
#     for _ in range(100_000_000):
#         count+=1
#     print(f"{threading.current_thread().name} Finished brewing")

# t1=threading.Thread(target=brew_chai,name="Barishta-1")
# t2=threading.Thread(target=brew_chai,name="Barishta-2")

# start=time.time()
# t1.start()
# t2.start()
# t1.join()
# t2.join()
# end=time.time()
# print(f"total time taken: {end - start:.2f} seconds")

from multiprocessing import Process
import time

def crunch_num():
    print(f"starting the count process...")
    count=0
    for _ in range(100_000_000):
        count+=1
    print("Ending the count process...")

if __name__=="__main__":
    start=time.time()
    p1=Process(target=crunch_num)
    p2=Process(target=crunch_num)

    p1.start()
    p2.start()
    p1.join()
    p2.join()
    end = time.time()

    print(f"Total time with multi-processing is {end - start:.2f} seconds")
