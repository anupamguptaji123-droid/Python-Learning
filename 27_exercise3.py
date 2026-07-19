# +++++++++++++ Kaun Banega karopati ++++++++++++++++

questions = [
  ["which language is used to create facebook?",
 "Python", "french", "javascript", "PHP", "None", 4],

  ["which language is used to create facebook?",
 "Python", "french", "javascript", "PHP", "None", 4],

  ["which language is used to create facebook?",
 "Python", "french", "javascript", "PHP", "None", 4],

  ["which language is used to create facebook?",
 "Python", "french", "javascript", "PHP", "None", 4],

["which language is used to create facebook?",
 "Python", "french", "javascript", "PHP", "None", 4],

["which language is used to create facebook?",
 "Python", "french", "javascript", "PHP", "None", 4],

["which language is used to create facebook?",
 "Python", "french", "javascript", "PHP", "None", 4],

["which language is used to create facebook?",
 "Python", "french", "javascript", "PHP", "None", 4],

["which language is used to create facebook?",
 "Python", "french", "javascript", "PHP", "None", 4],

["which language is used to create facebook?",
 "Python", "french", "javascript", "PHP", "None", 4],

["which language is used to create facebook?",
 "Python", "french", "javascript", "PHP", "None", 4],

["which language is used to create facebook?",
 "Python", "french", "javascript", "PHP", "None", 4],

["which language is used to create facebook?",
 "Python", "french", "javascript", "PHP", "None", 4],

["which language is used to create facebook?",
 "Python", "french", "javascript", "PHP", "None", 4],

["which language is used to create facebook?",
 "Python", "french", "javascript", "PHP", "None", 4],

]

levels = [1000, 2000, 3000, 5000, 10000, 20000, 40000, 80000, 160000, 320000, 640000, 1250000, 2500000, 5000000, 10000000]
money = 0

for i in range(0, len(questions)):
    question = questions[i]
    print(f"\n\nQuestion for Rs. {levels[i]}")
    print(f"a. {question[1]}  b. {question[2]}")
    print(f"c. {question[3]}  d. {question[4]}")
    
    reply = int(input("Enter your answer: (1-4) or 0 to quit "))


    if (reply == 0):
        money = levels[i-1]
        break
    if (reply == question[-1]):
        print(f"Correct answer, you have won Rs. {levels[i]}")
        # money = levels[i]
        if(i == 4):
            money = 10000
        elif(i == 9):
            money = 32000
        elif(i == 14):
            money = 100000
    else:
        print("Wrong answer!")
        break

print(f"your taking home money is Rs. {money}")
