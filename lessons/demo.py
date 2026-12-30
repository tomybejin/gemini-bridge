try:
    number = int("hello")
    print("It worked:", number)
except ValueError as error:
    print("Something went wrong:", error)

print("The program is still running!")
