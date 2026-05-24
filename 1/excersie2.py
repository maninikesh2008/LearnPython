# Python code for weight conversion between pounds and kilograms.
# The user selects a conversion direction and enters the value to convert.

def pounds_to_kilograms(pounds):
    """Convert pounds to kilograms."""
    kilograms = pounds * 0.45359237  # 1 pound is equal to 0.45359237 kilograms
    return kilograms

def kilograms_to_pounds(kilograms):
    """Convert kilograms to pounds."""
    pounds = kilograms / 0.45359237  # 1 kilogram is equal to 2.20462262185 pounds
    return pounds

# Example usage:
choice = input("Enter '1' to convert from pounds to kilograms, or '2' to convert from kilograms to pounds: ")
if choice == '1':
    weight_in_pounds = float(input("Enter weight in pounds: "))  # convert the input to float
    weight_in_kilograms = pounds_to_kilograms(weight_in_pounds)
    print(f"{weight_in_pounds} pounds is equal to {weight_in_kilograms:.2f} kilograms.")
elif choice == '2':
    weight_in_kilograms = float(input("Enter weight in kilograms: "))  # convert the input to float
    weight_in_pounds = kilograms_to_pounds(weight_in_kilograms)
    print(f"{weight_in_kilograms} kilograms is equal to {weight_in_pounds:.2f} pounds.")
else:
    print("Invalid option. Please run the program again and choose 1 or 2.")