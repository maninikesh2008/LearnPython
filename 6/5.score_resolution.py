# variable scope = where a varaible is visible and accessible 
# scopre resolution = LEGB Rule while using a varaible 
                    #   Local -> Enclosed -> Global -> Built-In

# Local with in a function
def func1():
    a =1 # Local scope, varaible a is local to func1
    print(a)

def func2():
    b=2 # Local scope, varaible b is local to func2
    print(b)
func1()
func2()  
# enclosed 
def func3():
    x=1 
    def func4():
        print(x) # Enclosed scope, varaible x is enclosed to func3
    func4()
func3()               
# global meaning outside of any function
def func5():
    print(x) 
def func6():
    print(x) 
x = 5 # Global scope varaible, outside of any function
func5()
func6()   

# Built-in varaible 
from math import e
def funce():
    print(e)

print(e)
e =3
funce()