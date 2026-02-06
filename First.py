# This is a comment, the interpreter ignores this line (#)
# print(...)
# var = ...

#Varbiles in python are dynamic
message = "Hi, this is a message."
# "=" is a assigment operator.  left-varable, right-value
name = input("What is your name: ")
# input("..."): Built in function, input function.  Gives us so we don't need to create that fuction.
# input("...") stores string input from terminal to the related varible.
print(name)


print(message, name, end="SLDPK", sep="@")
print("This is how you don't want a space")
# The program will assume the print ends with a new line, end="/n"
# And the seperater is a space, sep=" "


#MATH
num1 = int(input("Num1: "))
num2 = int(input("Num2: "))
# input always reads as String.
#int() coverts the input as int.  CANNOT input a String or other stuff.
print(num1 + num2)