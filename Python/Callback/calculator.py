def add(a,b):
    return a+b
def subtract(a,b):
    return a-b
def multiply(a,b):
    return a*b
def division(a,b):
    if b!=0:
        return a/b
    return "Zero Division Error"
def calculator(callback,a,b):
    return callback(a,b)
a=int(input("Enter a first number : "))
b=int(input("Enter the second number : "))
print("Addition : ",calculator(add,a,b))
print("Subtraction : ",calculator(subtract,a,b))
print("Multiplication : ",calculator(multiply,a,b))
print("Division : ",calculator(division,a,b))