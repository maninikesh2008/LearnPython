# Dictionary — a collection of key-value pairs {key: value}. Ordered and changeable, but no duplicate keys.

capitals = {"USA": "WashingtonDC", "India": "NewDelhi", "China": "Beijin", "Russia": "Mascow"}

#print(dir(capitals))
#print(help(capitals))

print(capitals.get("USA"))
print(capitals.get("Japan"))  # Not in our dictionary; expected output: None

if capitals.get("Japan"): 
    print("Capital Exists")
else:
    print("Capital DOes not exists")

print() 

capitals.update({"Germany": "Berlin"})
capitals.update({"USA": "NY"})
capitals.pop("China")
capitals.popitem()  # Remove the last inserted key-value pair

print(capitals)

keys = capitals.keys()
print(keys)

for key in keys:
    print(key)

values = capitals.values()
print(values)

for value in values:
    print(value)

items = capitals.items()
print(items)

for key,value in items:
    print(f"{key}:{value}")
capitals.clear()
print(capitals)

