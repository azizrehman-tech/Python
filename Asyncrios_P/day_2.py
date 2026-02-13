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

import asyncio
import time
from concurrent.futures import ThreadPoolExecutor

def check_stock(item):
    print(f"Checking {item} in store...")
    time.sleep(3) # Blocking operation
    return f"{item} stock: 42"

async def main():
    loop = asyncio.get_running_loop()
    with ThreadPoolExecutor() as pool:
        result = await loop.run_in_executor(pool, check_stock, "Masala chai")
        print(result)

asyncio.run(main())
