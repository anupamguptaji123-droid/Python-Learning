# snake water gun
# snake, water and gun is a variation of the childeren game "rock-paper-scissor" where players use hand gesture rperesents a snake, water, or a gun the gun beats the snake, the water beats the snake beats rhe water.
# Write a python program ro create a snake water gun game in python using it-else statements do not create any fancy GUI use proper functions to check for win

import random

def check(comp, user):
 if comp ==  user:
  return 0
 if (comp == 0 and user == 1):
  return -1
 if (comp == -1 and user == 0):
  return -1
 if(comp == 1 and user == -1):
  return -1

  
comp = random.randint(0, 2)
user = int(input("0 for snake and 1 for water and 2 for gun : "))

score = check(comp, user)

print("you: ", user)
print("computer: ", comp)

if(score == 0):
 print("Its a draw")
elif (score == -1):
 print("you loose")
else:
 print("you win")