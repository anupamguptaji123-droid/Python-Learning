# import time 
# timestamp = time.strftime('%H:%M:%S')
# print(timestamp)
# timestamp = time.strftime("%H")
# print(timestamp)
# tempstamp = time.strftime('%M')
# print(timestamp)
# timestamp = time.strftime('%S')
# print(timestamp)

import time 
t = time.strftime('%H:%M:%S')
hour = int(time.strftime('%H'))
# hour = int(input("Enter the hour:"))
print(hour)

if(hour>=0 and hour<12):
  print("Good Morning Sir!")
if(hour>=12 and hour<17):
  print('Good Aftrenoon Sir!')
if(hour>=17 and hour<20):
  print("Good Evening Sir!")
if(hour>=20 and hour<24):
  print("Good Night Sir!")
