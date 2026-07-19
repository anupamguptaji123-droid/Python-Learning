# Write a python to translate a message into scret code language. Use the rules below to translate normal English into secret code language

# coding:
# if the word contains atleast 3 characters, remove the first and append it at the end 
# now append three random characters at the starting and the  end 
# else:
# simply reverse the SyntaxWarning

# Decoding :
# if the word contains less than 3 characters, reverse it
# else:
#   remove 3 random character from start and end. Noe remove the last letter and append it to the begining

# your program should ask whether you want to code or decode
 

# ++++++++++++ coding +++++++++++++++++++++++

# st = input("Enter the message: ")
# words = st.split(" ")
# coding = True
# if(coding):
#   nwords = []
#   for word in words:
#     if(len(word)>=3):
#      r1 = "sfg"
#      r2 ="trf"
#      stnew = r1 +word[1:] +word[0] +r2
#      nwords.append(stnew)
#     else:
#       nwords.append(word[::-1])
#   print(" ".join(nwords))

# else:
#  pass

# ++++++++++++++++++++ Decoding +++++++++++++++++

# st = input("Enter the message: ")
# words = st.split(" ")
# coding = False
# if(coding):
#   nwords = []
#   for word in words:
#     if(len(word)>=3):
#      r1 = "sfg"
#      r2 ="trf"
#      stnew = r1 + word[1:] + word[0] + r2
#      nwords.append(stnew)
#     else:
#       nwords.append(word[::-1])
#   print(" ".join(nwords))

# else:
#   nwords = []
#   for word in words:
#     if(len(word)>=3):
#       stnew = word[3:-3]
#       stnew = stnew[-1] + stnew[:-1]
#       nwords.append(stnew)
#     else:
#       nwords.append(word[::-1])
#   print(" ".join(nwords))


st = input("Enter the message: ")
words = st.split(" ")
coding = input("1 for Coding or 0 for Decoding: ")
coding = True if (coding=="1") else False
print(coding)
if(coding):
  nwords = []
  for word in words:
    if(len(word)>=3):
    #  r1 = "sfg"
    #  r2 = "khj"
       import random
       import string
       r1 = ''.join(random.choices(string.ascii_lowercase, k=3))
       r2 = ''.join(random.choices(string.ascii_lowercase, k=3))
       stnew = r1 + word[1:] + word[0] + r2
       nwords.append(stnew)
    else:
      nwords.append(word[::-1])
  print(" ".join(nwords))
else:
  nwords = []
  for word in words:
    if(len(word)>=7):
      stnew = word[3:-3]  #it remove first 3 and last 3 random letters
      stnew = stnew[-1] + stnew[:-1]  # it move last letter to the front
      nwords.append(stnew)
    else:
      nwords.append(word[::-1])
  print(" ".join(nwords))

