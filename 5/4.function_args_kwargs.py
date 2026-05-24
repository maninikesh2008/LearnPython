# ARBITARY Arguments
# *args(arguments) = allow to pass multiple non-key arguments
# *kwargs(key-word arguments) = allow to pass multiple keyword-arguments
# * unpacking operator; pack all arguments into a tuple for args and dictionaty for kwargs

def add1(a,b):
    return a+b
print(add1(1,2))
#print(add1(1,2,3,4,5)) #TypeError: add1() takes 2 positional arguments but 5 were given

def add2(*args):
    total =0
    for arg in args:
        total += arg
    return total


print(add2(1,2,3,4,5))

def add3(*nums):
    total =0
    for num in nums:
        total += num
    return total

print(add3(1,2,3,4,5))

def display(*args):
    for arg in args:
        print(arg, end="")
       
display("John", "Wick", "I")
print()
display("John", "Wick", "II")
print()
display("John", "Wick", "III")
print()

def address(**kwargs):
    for key,value in kwargs.items():
        print(f"{key}: {value}")

address(street="1600 Penn Ave.", 
        city="New",
        State="ZZY",
        zip="00001")

def shipping_lable(*args, **kwargs):
    for arg in args:
        print(arg, end=" ")
    print()
    print(f"{kwargs.get('street')}")
    print(f"{kwargs.get('city')}")
    print(f"{kwargs.get('State')}")
    print(f"{kwargs.get('zip')}")

shipping_lable("Mr.", "John", "Wick", "II", 
                street="1600 Pev. Ave.", 
                city="New",
                State="ZZY",
                zip="00001")