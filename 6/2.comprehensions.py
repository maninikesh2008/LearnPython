# List comprhensions = A concise way to create lists in python
#                     compact and easier to read than traditional loops
#                     [expression for values in iterable if conidtion]

# Traditional Loop
double=[]
for x in range(1,10):
    double.append(x * 2)
print(double)

# Comprehension ['expression' 'for values in iterable' 'if conidtion']
double = [x * 2 for x in range(1,10)]
print(double)
triple = [y * 3 for y in range(1,10)]
print(triple)
square = [s * s for s in range(1,10)]
print(square)

fruits = ["apple", "orange", "banana"]
fruit_upper= [fruit.upper() for fruit in fruits]
print(fruit_upper)

fruit_char = [fruit[0] for fruit in fruits]
print(fruit_char)

numbers = [6,-4,3,-1,-2,1,7,0]
positive_num = [num for num in numbers if num >=0]
negative_num = [num for num in numbers if num <0]
print(f"Positive numbers in the list are{positive_num}")
print(f"Negative numbers in the list are{negative_num}")
even_num = [num for num in numbers if num %2 ==0]
oddnum = [num for num in numbers if num %2 == 1 ]
print(f"Even numbers in the list are{even_num}")
print(f"Odd numbers in the list are{oddnum}")

grades = [88, 76,50,80,93,92,99]
passing_grades = [grade for grade in grades if grade >= 60]
print(passing_grades)