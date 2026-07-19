# # to create folder
# import os
# os.mkdir("data")

# # to create floder under data
# import os
# if(not os.path.exists("data")):
#   os.mkdir("data")

# for i in range(0,100):
#   os.mkdir(f"data/Day{i+1}")


import os
if(not os.path.exists("data")):
  os.mkdir("data")

for i in range(0,100):
  os.mkdir(f"data/Day{i+1}")


