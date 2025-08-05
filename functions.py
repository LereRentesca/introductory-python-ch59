#Functions
#Is a block of code which only runs when it's called
#We can pass data, known as parameters and the function can return data as a result

#Simple function without parameters
def my_function():
    print("This is my function")
    
def other_function():
    print("This is another function!")

#Functions with parameters
def print_full_name(fname, flast_name):
    print(f"The name is: {fname} {flast_name}")

#print_full_name("Luis","Renteria")
#print_full_name(flast_name="Renteria",fname="Luis")

#Functions that returns something
def get_full_name(fname, flast_name):
    return f"{fname} {flast_name}"

full_name = get_full_name("Luis","Renteria") #Luis Renteria
print(full_name)

def subtract(x,y):
    return x-y

res = subtract(1,3)
print(res)