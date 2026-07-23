# import multiprocessing
# import requests

# def downloadFile(url, name):
#   print(f"Started Downloading {name}")
#   response = requests.get(url)
#   open(f"image/file{name}.jpg", "wb").write(response.content)
#   print(f"Finished Downloading {name}")

# url ="https://img.freepik.com/premium-photo/random-best-photo_865967-170842.jpg"

# pros = []
# for i  in range(5):
#   downloadFile(url, i)
#   p = multiprocessing.Process(target=downloadFile, args=[url, i])
#   p.start()
#   pros.append(p)

# for p in pros:
#   p.join()



import concurrent.futures
import requests

def downloadFile(url, name):
  print(f"Started Downloading {name}")
  response = requests.get(url)
  open(f"image/file{name}.jpg", "wb").write(response.content)
  print(f"Finished Downloading {name}")

url ="https://img.freepik.com/premium-photo/random-best-photo_865967-170842.jpg"

with concurrent.futures.ThreadPoolExecutor() as executor:
  l1 = [url for i  in range(6)]
  l2 = [i for i in range(6)]
  results = executor.map(downloadFile, l1, l2)
  for r in results:
    print(r)