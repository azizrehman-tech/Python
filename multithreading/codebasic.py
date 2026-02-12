# import time
# import threading
# def cal_square(number):
#     print("Square of a number")
#     for n in number:
#         time.sleep(0.2)
#         print("Square :",n*n)

# def cal_cube(number):
#     print("Cube of a number")
#     for n in number:
#         time.sleep(0.2)
#         print("Cube :",n*n*n)

# arr=[2,3,8,9]
# t=time.time()
# t1=threading.Thread(target=cal_square,args=(arr,))
# t2=threading.Thread(target=cal_cube,args=(arr,))
# t1.start()
# t2.start()
# t1.join()
# t2.join()


# print("done in :",time.time()-t)
# print("huh, I am done with my work..")

# import time
# from multiprocessing import Process
# square_result=[]
# def cal_square(number):
#     global square_result
#     for n in number:
#         square_result.append(n*n)
#         print("cube",str(n*n))
#     print("Result",square_result)

# if __name__=="__main__":
#     arr=[2,3,8,9]
#     p1=Process(target=cal_square,args=(arr,))
#     p1.start()
#     p1.join()
#     print("Result",square_result)
#     print("Done")

import time
from multiprocessing import Process,Array,Value

# def cal_square(number,result,v):
#     v.value=5.67
#     for idx,n in enumerate(number):
#         result[idx]=n*n
# if __name__=="__main__":
#     number=[2,3,5]
#     result=Array('i',3)
#     v=Value('d',0.0)
#     p=Process(target=cal_square,args=(number,result,v))
#     p.start()
#     p.join()
#     print(result[:])
#     print(v.value)

# import multiprocessing
# def cal_square(number,q):
#     for n in number:
#      q.put(n*n)

# if __name__=="__main__":
#    numbers=[2,3,5]
#    q=multiprocessing.Queue()
#    p=multiprocessing.Process(target=cal_square,args=(numbers,q))
#    p.start()
#    p.join()
#    while q.empty() is False:
#       print(q.get())


import time
from multiprocessing import Pool

# def deposit(balance, lock):
#     for i in range(100):
#         time.sleep(0.01)
#         with lock:
#             balance.value = balance.value + 1

# def withdraw(balance, lock):
#     for i in range(100):
#         time.sleep(0.01)
#         with lock:
#             balance.value = balance.value - 1

# if __name__ == "__main__":
#     balance = multiprocessing.Value('i', 200)
#     lock = multiprocessing.Lock()

#     d = multiprocessing.Process(target=deposit, args=(balance, lock))
#     w = multiprocessing.Process(target=withdraw, args=(balance, lock))

#     d.start()
#     w.start()

#     d.join()
#     w.join()

#     print("Final Balance:", balance.value)


# def f(n):
#     return n*n

# if __name__=="__main__":
#     array=[1,2,3,4,5]
#     p=Pool()
#     result=p.map(f,array)
#     print(result)

def f(n):
    sum=0
    for x in range(10000):
        sum+=x*x
    return sum

if __name__=="__main__":
    t=time.time()
    p=Pool()
    result=p.map(f,range(10000))
    p.close()
    p.join()
    print("Pool took time:",time.time()-t)

    t2=time.time()
    result=[]
    for x in range(10000):
        result.append(f(x))
    print("serial processing",time.time()-t2)

