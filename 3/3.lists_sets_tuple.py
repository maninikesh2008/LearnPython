# Collection = single variable used to store multiple values 
#   list = [] Ordered and changeable. Duplicates OK
#   set = {} unordered and immutable no duplicates 
#   Tuple = () Ordered and unchangeable, duplicates ok FASTER
#   Dictonary - Seperate section

fruits = ["Mango", "Apple", "Orange"]

print(fruits[1]) # Apple
print(fruits[0:3]) # First 3 elements or [:3]
print(fruits[::-1]) # backward
print(fruits[0:3:2]) # every other element

for fruit in fruits:  # use - if collection is fruitss .. use counter as singular of collection name fruits 
    print(fruit)

print("Apple" in fruits)
fruits[1] = "PineApple" # Apple is repalced by PineApple
print("Apple" in fruits)

fruits.append("CHerry")
print(fruits)
fruits.sort()
print(fruits)
fruits.reverse()
print(fruits)
print(len(fruits))
print(fruits.count("Orange"))

fruits.append("Orange") # Orange alredy exists so no append and list cannot have duplicates
print(fruits)
fruits.append("Berry") # Berry doesnot exists so its appended in the end
print(fruits)
fruits.insert(1,"Kiwi") # Kiwi does not exists so its inserted at [1] in the end
print(fruits)
# List all the attributes for collections 
#print(dir(fruits))
#print(help(fruits))



####### SETS #########


fruits_s = {"Mango", "Apple", "Orange", "Pineapple", "Apple"} # cannot have duplciates so Apple is printed only once 

print(fruits_s)

fruits_s.add("Kiwi") # its added with no specific index
print(fruits_s)

fruits_s.remove("Apple") # Both Apples are removed, list was only initailized with single Apple 
print(fruits_s)

fruits_s.pop()
print(fruits_s) # One random element in the collection removed.
for fruit in fruits_s:
    print(fruit)

####### Tuple (Ordered and unchangeable) ########

fruits_t= ("Mango", "Apple", "Orange")

print(len(fruits_t))

print(fruits_t.count("Apple"))

for fruit in fruits_t:
    print(fruit)