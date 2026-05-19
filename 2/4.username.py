username = input("Enter your username: ")
if len(username) > 12:
    print("Username must be at most 12 characters long.")
elif " " in username:
    print("Username must not contain spaces.")
else:
    print("Username is valid.")

password = input("Enter your password: ")
if len(password) < 8:
    print("Password must be at least 8 characters long.")
elif not any(char.isdigit() for char in password):
    print("Password must contain at least one digit.")
elif not any(char.isupper() for char in password):
    print("Password must contain at least one uppercase letter.")
elif not any(char.islower() for char in password):
    print("Password must contain at least one lowercase letter.")
else:
    print("Password is valid.")