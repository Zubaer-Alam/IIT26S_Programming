print("Program starting.")
print(
    "This is a program with simple menu, where you can choose "
    "which operation the program performs."
)

Name = input("Before the menu, please insert your name: ")

print()
print("Options:")
print("1 - Print welcome message")
print("2 - Print the name backwards")
print("3 - Print the first character")
print("4 - Show the amount of characters in the name")
print("0 - Exit")

Choice = int(input("Your choice: "))

if Choice == 1:
    print(f"Welcome {Name}!")

elif Choice == 2:
    NameBackwards = Name[::-1]
    print(f'Your name backwards is "{NameBackwards}"')

elif Choice == 3:
    FirstChar = Name[0]
    print(f'The first character in name "{Name}" is "{FirstChar}"')

elif Choice == 4:
    NameLength = len(Name)
    print(f'There are {NameLength} characters in the name "{Name}"')

elif Choice == 0:
    print("Exiting...")

else:
    print("Unknown option.")

print()
print("Program ending.")