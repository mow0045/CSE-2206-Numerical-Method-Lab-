marks=int(input("Enter your marks: "))


if marks<=100 and marks>=90:
    print("Grade A")
elif marks<=89 and marks>=80:
    print("Grade B")
elif marks<=79 and marks>=70:
    print("Grade C")
elif marks<=69 and marks>=60:
    print("Grade D")
else:
    print("Grade F")