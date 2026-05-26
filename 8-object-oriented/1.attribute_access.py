# Object = A bundle of related attributess (varaibles) and methods(functions)
#             E.g: Phone, Cup, Book
#             you need a class to create many objects 
# Class -  (blueprint) used to design the structure and layput of an object.
# A method is a function that belongs to an object. e.g. With a Phone you can make a call. 

class Car:
    def __init__(self, model, year, color, for_sale): # method to create object
        self.model = model
        self.year = year
        self.color = color
        self.for_Sale = for_sale

Car1 = Car("BMW", 2024, "red", False)
Car2 = Car("Ford", 2026, "blue", True )
print(Car1)

print(Car1.model)
print(Car1.year)
print(Car1.color)
print(Car1.for_Sale)

print(Car2.model)
print(Car2.year)
print(Car2.color)
print(Car2.for_Sale)