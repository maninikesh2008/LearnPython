# Countdown timer

import time

mytime = int(input("Enter time in seconds: "))
for x in range(0, mytime):
    print(x)
    time.sleep(1)

print("TIME is UP")

for x in range(mytime, 0, -1):  # countdown
    print(x)
    time.sleep(1)

print("TIME is UP")

for x in range(mytime, 0, -1):  # countdown displaying H:MM:SS
    seconds = x % 60  # remainder seconds
    minutes = int(x / 60) % 60  # leftover minutes
    hours = int(x / 3600) % 60  # hours
    print(f"{hours:02}:{minutes:02}:{seconds:02}")  # display zero-padded time
    time.sleep(1)

print("TIME is UP")