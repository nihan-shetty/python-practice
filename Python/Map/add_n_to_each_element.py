n=int(input("Enter the size of list : "))
li=list()
for i in range(0,n):
    a=int(input("Enter the element : "))
    li.append(a)
b=int(input("Enter the number to add to each element : "))
print("Now we are going to increase each element by n")
result=list(map(lambda x:x+b,li))
print("The final result is : ",result)
