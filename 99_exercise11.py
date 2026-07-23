# Exercise 11 - Drink water Reminder (solution)
# write a python program which reminds you of drinking water ever hour or two. your program can either beep or send desktop notifications for a specfic operating system
  

# only speak
# import time
# import pyttsx3

# REPEAT_INTERVAL = 5 # 1 hour

# engine = pyttsx3.init()

# while True:
#     engine.say("Hey Anu, please drink water!")
#     engine.runAndWait()

#     time.sleep(REPEAT_INTERVAL)



# for both 
import time
from win10toast import ToastNotifier
import pyttsx3

# Reminder interval
REPEAT_INTERVAL = 3  # 1 hour (3600 seconds)

# Create notification object
toast = ToastNotifier()

# Create text-to-speech engine
engine = pyttsx3.init()

while True:
    # Show Windows notification
    toast.show_toast(
        "Drink Water Reminder",
        "Hey Anu, please drink water!",
        duration=10
    )

    # Speak the reminder
    engine.say("Hey Anu, please drink water!")
    engine.runAndWait()

    # Wait for 1 hour
    time.sleep(REPEAT_INTERVAL)