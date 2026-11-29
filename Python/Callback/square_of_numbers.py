def square(num):
    return num**2

def calculate(callback,numbers):
    result=[]
    for num in numbers:
        result.append(callback(num))
    return result

numbers=[2,3,4,5,6]
print("Squared List : ",calculate(square,numbers))