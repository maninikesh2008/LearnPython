# Temperature conversion between Centigrade and Fahrenheit.
# Enter 1 to convert Celsius to Fahrenheit, or 2 to convert Fahrenheit to Celsius.
choice = input("Enter 1 to convert Centigrade to Fahrenheit, or 2 to convert Fahrenheit to Centegrade: ")
if choice == '1':
    cent = float(input("Enter temp in Centegrade: "))  # read centigrade input as a float
    fahr = (cent * 9 / 5) + 32  # convert to Fahrenheit using the formula F = C * 9/5 + 32
    print(f"{cent} degrees Centigrade is equal to {fahr} degrees Fahrenheit.")
elif choice == '2':
    fahr = float(input("Enter temp in Fahrenheit: "))  # read Fahrenheit input as a float
    cent = (fahr - 32) * 5 / 9  # convert to Centigrade using the formula C = (F - 32) * 5/9
    print(f"{fahr} degrees Fahrenheit is equal to {cent} degrees Centigrade.")
else:
    print("Invalid choice. Please enter 1 or 2.")