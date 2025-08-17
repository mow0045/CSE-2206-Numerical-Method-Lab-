char=str(input("Enter a character: "))

if char>="a" and char<="z":
    print("Lowercase")
elif char>="A" and char<="Z":
    print("Uppercase")
else:
    print("Special character")