# Nested Loop = A loop within another loop(outer & inner loops) - Can be any combiniation of for or while loop 
# Outer Loop: 
#   inner Loop:

for x in range(1,10):
    for y in range(1,9):
        print(y , end="")
    print()

# Print symbol in loops

rows = int(input("Enter No. Of Rows: "))
columns = int(input("Enter No Of Columns: "))
symbol = input("enter a symbol to use: ")

for x in range(rows):
    for y in range(columns):
        print(symbol , end="")
    print()