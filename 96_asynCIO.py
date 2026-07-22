# import time
# import asyncio

# async def function1():
#   await asyncio.sleep(1)
#   print("func 1")
#   return("Anu")

# async def function2():
#   await asyncio.sleep(1)
#   print("func 2")
#   return("gupta")
  
# async def function3():
#   await asyncio.sleep(4)
#   print("func 3")
#   return("rani")

# async def main():
#   L = await asyncio.gather(
#     function1(),
#     function2(),
#     function3(),
#   )
#   print(L)

# # task = asyncio.create_task(function1())
# # await function1()
# # await function2()
# # await function3()

# asyncio.run(main())

# async def main():
#  await function1()
#  await function2()
#  await function3()

# asyncio.run(main())


import time
import asyncio
import requests

async def function1():
  URL = "https://getwallpapers.com/wallpaper/full/e/5/a/299879.jpg"
  response = requests.get(URL)
  open("nature.jpg", "wb").write(response.content)

  print("func 1")
  return("Anu")

async def function2():
  URL = "https://wallpapercave.com/wp/wp7578174.jpg"
  response = requests.get(URL)
  open("nature2.jpg", "wb").write(response.content)

  print("func 2")
  return("gupta")
  
async def function3():
  URL = "https://wallpapercave.com/wp/wp2767312.jpg"
  response = requests.get(URL)
  open("nature3.jpg", "wb").write(response.content)

  print("func 3")
  return("rani")

async def main():
  # await function1()
  # await function2()   # ye ek ek krka
  # await function3()
  # # return 3

  L = await asyncio.gather(
    function1(),
    function2(),
    function3(),    # ye ek sath sara download krega
  )
  print(L)

# task = asyncio.create_task(function1())
# await function1()
# await function2()
# await function3()


asyncio.run(main())
