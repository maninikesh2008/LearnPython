# For Loops = execute a block of code fixed number of times, iterate over a range, string, sequence 
# While Loop = execute a block of code as long as specified condition remains true

for x in range(1, 11): # Print 1 to 10 
    print(x)
print("-----")
for x in range(1, 11, 2): # Print 1 to 10, count by 2's - 1,3,5,7,9
    print(x)
print("-----")
for x in range(1, 11, 3): # Print 1 to 10, count by 3's - 1,4,7,10
    print(x)
print("-----")

number = "23-45-47"
for x in number:
    print(x)
print("-----")
text = "Hello World"
for x in text:
    print(x)
print("-----")

for x in range(1,21):
    if x == 13:
        continue # Skip over an iteration use continue 
    if x == 20:
        break # break the iteration using break 
    else:
        print(x)