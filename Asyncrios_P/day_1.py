import asyncio
import time
import aiohttp
# async def brew_chai():
#     print("Brewing chai....")
#     await asyncio.sleep(2)
#     print("chai is ready...")

# asyncio.run(brew_chai())


# def brew_chai():
#     print("Brewing chai.... ")
#     time.sleep(2)
#     print("chai is ready...")
# brew_chai()



# async def brew():
#     print("chai is making....")
#     await asyncio.sleep(3)
#     print("chai is ready...")

# asyncio.run(brew())

# without asyncio

# def task(name):
#     print(f"First name:{name}")
#     time.sleep(2)
#     print(f"End name:{name}")

# task("Aziz")
# task("Aziz")

# async def task_(name):
#     print(f"Start name:{name}")
#     await asyncio.sleep(2)
#     print(f"End name:{name}")

# async def main():
#     await asyncio.gather(
#         task_("Sohail"),
#         task_("Ahmad")
#     )

# asyncio.run(main())
# import asyncio
# import time
# async def brew(name):
#     print(f"Brewing {name}...")
#     await asyncio.sleep(3)
#     # time.sleep(3)
#     print(f" {name} is ready...")


# async def main():
#     await asyncio.gather(
#         brew("Masala chai"),
#         brew("Green chai"),
#         brew("Ginger chai"),
#     )

# asyncio.run(main())

# async def fetch(id):
#     print(f"Fetching data for id: {id}")
#     await asyncio.sleep(2)
#     print(f"Data fetched for id: {id}")
#     return f"Data {id}"

# async def main():
#     # ids = [1, 2, 3, 4, 5]
#     # tasks = [fetch(id) for id in ids]
#     # results = await asyncio.gather(*tasks)
#     # print("All data fetched:", results)
#     results=await asyncio.gather(
#         fetch(1),
#         fetch(2),
#         fetch(3),
#     )
#     print("All data fetched:", results)
# asyncio.run(main())

# async def task_A():
#     print("task A started")
#     await asyncio.sleep(3)
#     print("task A Finished")

# async def task_B():
#     print("task B started")
#     await asyncio.sleep(3)
#     print("task B Finished")

# async def main():
#     await asyncio.gather(
#         task_A(),
#         task_B()
#     )
# start = time.time()
# asyncio.run(main())
# end = time.time()
# print("Total time taken:",end-start)
async def fetch_url(session,url):
    async with session.get(url) as response:
        print(f"Fetched {url} with status {response.status}")


async def main():
    urls= ["https://httpbin.org/delay/2"] * 3
    async with aiohttp.ClientSession()as session:
        tasks = [fetch_url(session,url) for url in urls]
        await asyncio.gather(*tasks)

asyncio.run(main())
