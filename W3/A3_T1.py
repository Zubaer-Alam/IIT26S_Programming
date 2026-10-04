print("Program starting.")
print("Insert two integers.")

First = int(input("Insert first integer: "))
Second = int(input("Insert second integer: "))

print("Comparing inserted integers.")

if First > Second:
    print("First integer is greater.")
elif Second > First:
    print("Second integer is greater.")
else:
    print("Integers are the same")

print()

Sum = First + Second

print("Adding integers together")
print(f"{First} + {Second} = {Sum}")

print()
print("Checking the parity of the sum...")

if Sum % 2 == 0:
    print("Sum is even.")
else:
    print("Sum is odd.")

print("Program ending.")