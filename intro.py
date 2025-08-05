print("Hello World from Python!")
print(2)
print(5+3)
print(True)

#This is a comment
"""
Multiple line comment
"""

#Creating variables
name = "Luis"
age = 24
middle_name = "Esteban"
last_name = "Renteria"
found = False

print(name)
#Concatenation
print("My name is: " + name + ", and I'm " + str(age) + " years old.")
print("Did he showed up to the class? " + str(found))

#The f format
#f"" or f""""""
print(f"My name is: {name}, and I'm {age} years old!")
print(f"""My name is: {name}
I like programming in python""")

#The type() function helps ut to know the data type of the variable
print(type(name))
print(type(age))
print(type(True))

#Casting
#Helps us to convert different data types
#str() - convert from any data type to String
#int() - convert string number to Numeric values
#float() - convert string number to Float type
print(20+int("20"))
print(20+age)
print(20+int(2.98))
print(20+float("2.98"))

#input method
#is going to allow us to interact with the terminal and pass some values
#input()
# print(input())
# print(input("Enter you name here: "))
# print(type(input("Enter your age here: ")))
# new_age = int(input("Enter a new age: "))
# print(age + new_age)

x = int(input("Enter a first value: "))
y = int(input("Enter a second value: "))
print(x+y)