n = int(input("Enter the size of list : "))
li=list()
for i in range(0,n):
    a=int(input("Enter the element : "))
    li.append(a)
print("Now we gone a square all numbers you entered")
result=list(map(lambda x:x**2,li))
print("The final result is : ",result)