# import time
# import asyncio
# async def task1():
#     print("Task 1: Starting")
#     await asyncio.sleep(2)
#     print("Task 1: Completed")

# async def task2():
#     print("Task 2: Starting")
#     await asyncio.sleep(1)
#     print("Task 2: Completed")

# async def main():
#     t1=asyncio.create_task(task1())
#     t2=asyncio.create_task(task2())
#     await t1
#     await t2

# asyncio.run(main())

# import asyncio

# async def task1():
#     await asyncio.sleep(1)
#     print("Task 1 done")

# async def task2():
#     await asyncio.sleep(1)
#     raise ValueError("Something went wrong!")

# async def main():
#     results = await asyncio.gather(
#         task1(),
#         task2(),
#         return_exceptions=True
#     )
    
#     print(results)

# asyncio.run(main())


import asyncio

async def task1():
    await asyncio.sleep(3)
    print("Task 1 done")

async def task2():
    await asyncio.sleep(1)

async def task3():
    await asyncio.sleep(2)
    print("Task 3 done")

async def main():
    t1 = asyncio.create_task(task1())
    t2 = asyncio.create_task(task2())
    t3 = asyncio.create_task(task3())
    await t1
    t2.cancel()
    t3.cancel()
    try:
        await t2
    except asyncio.CancelledError:
        print("Task 2 was cancelled")
    try:
        await t3
    except asyncio.CancelledError:
        print("Task 3 was cancelled")
    
    done, pending = await asyncio.wait([t1, t2, t3], return_when=asyncio.ALL_COMPLETED)
    print(f"Done tasks: {done}")

asyncio.run(main())



    

