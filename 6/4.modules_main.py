# Module - A file containing code you want to include in your program
#         use 'import' to include a module(built-in or your own)
#         useful to break up large program reusable seperate files

#print(help("modules"))
#print(help("math"))
import math
import datetime as d
print(math.pi)
print(d.date.today())

from math import e
print(math.e)
print(math.e ** math.pi)
print(math.e * math.pi)

import mYmodule

result = mYmodule.pi
print(result)

result = mYmodule.square(2)
print(result)

result = mYmodule.cube(4)

print(result)

result = mYmodule.circumference(6)
print(result)

result = mYmodule.area(4)
print(result)