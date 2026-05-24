# Keyword argument - an argument preceded by an identifier helps with readbility. Order of arguments doe not matter

def hello(greeting, title, first_name, last_name):

    print(f"{greeting} {title} {first_name} {last_name}")

hello("Hello", "Mr", "John", "Wick")
hello(greeting="Hello", title="Mr", first_name="John", last_name="Wick")

hello(greeting="Hello", last_name="Wick", title="Mr", first_name="John")

hello(last_name="Wick",greeting="Hello", title="Mr", first_name="John")

hello("Hello", "Mr", last_name="Wick", first_name="John")


for x in range(1,10):
    print(x, end="") ## end is a keyword argument
    print()
print("1","2","3","4","5", sep='-')

def get_phone(country,aread,first,last):
    return f"{country}-{aread}-{first}-{last}"

phone_num = get_phone(country=1, aread=123, first=456, last=7890)
print(phone_num)
