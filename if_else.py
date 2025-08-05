#If else statements
#Execute some logic or instructions if (and only IF) the condition it's correct
#We can catach with an else in case that the condition doesn't match
# Equals: a == b
# Not Equals: a != b
# Less than: a < b
# Greater than: a > b
# Less than ot equal: a <= b
# Grater than or equal: a >= b
age = 103

if age < 100:
    if age < 21:
        print("You're a minor without access!")
    else:
        print("You're younger than a 100 year old!") 
elif age==100:
    print("Congratulations, you got to live a century!")
else:
    print("Sorry, you're getting old!")


#Exercise
x = 8
y = 8
if x > y:
    print("Hello")
else:
    print("Welcome")

x = "Hello"
y = 'hello'

if x == y:
    print("It's the same word")
else:
    print("They're different")