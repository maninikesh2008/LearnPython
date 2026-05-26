print(__name__)
# Output: python3 7/script2.py 
# __main__ 

def fav_drink(drink):
    print(f"your favorite drink is {drink}")

def main():
    print("this is script 2")

if __name__=='__main__':
    main()

fav_drink("coffee")

# Output:python3 7/script2.py 
# __main__
# this is script 2
# your favorite drink is coffee
# main is only run while executing script 2 directly 