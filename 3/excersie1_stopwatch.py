# Countdown timer 

import time

mytime = int(input("Enter TIme in Seconds: "))
for x in range(0, mytime):
    print(x)
    time.sleep(1)

print("TIME is UP")

for x in range(mytime, 0 ,-1):  # Counter in anti-clock-wise
    print(x)
    time.sleep(1)

print("TIME is UP")

for x in range(mytime, 0 ,-1):  # Counter in anti-clock-wise
    seconds = x % 60. # Since every 60 seconds makes a full minute, the remainder is the number of "leftover" seconds that don't make a full minute.
    minutes = int(x / 60 ) % 60 #  total number of minutes in and % 60 gives you the "leftover" minutes that don't make a full hour.
    hours = int(x / 3600 ) % 60 # 3600 seconds in a hour
    print(f"{hours:02}:{minutes:02}:{seconds:02}") # Display 2 digits and 0 pad those digits
    time.sleep(1)

print("TIME is UP")