String=str(input("Enter a string: "))

reversed_String=" "

for char in String:
    reversed_String=char+reversed_String

print("Original String: ",String)
print("Reversed String: ",reversed_String)