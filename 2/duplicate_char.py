# Check for duplicate characters in a string
text = input("Enter a string: ")
has_duplicate = len(set(text)) != len(text)
if has_duplicate:
    seen = set()
    duplicates = set()
    for char in text:
        if char in seen:
            duplicates.add(char)
        else:
            seen.add(char)
    print("Duplicate characters:", ", ".join(duplicates))
else:
    print("The string does not have duplicate characters.")
