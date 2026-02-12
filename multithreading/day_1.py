# import time
# import threading
# def take_orders():
#     for i in range(1,4):
#         print(f"Taking order for #{i}")
#         time.sleep(2)

# def brew_chai():
#     for i in range(1,4):
#         print(f"brewing the chai for #{i}")
#         time.sleep(3)

# #create threads
# t1=threading.Thread(target=take_orders)
# t2=threading.Thread(target=brew_chai)

# t1.start()
# t2.start()
# #wait for to finish
# t1.join()
# t2.join()
# print("All order taken and chai is brew......")

import time
from multiprocessing import Process

def brew_chai(name):
    print(f"Start of {name} chai brewing")
    time.sleep(3)
    print(f"End of {name} chai brewing")

if __name__=="__main__":
    chai_maker=[Process(target=brew_chai,args=(f"Chai Maker #{i+1}",)) for i in range(3)]

    # Start all process
    for p in chai_maker:
        p.start()
    # wait for all to complete
    for p in chai_maker:
        p.join()
    print("All chai served")

