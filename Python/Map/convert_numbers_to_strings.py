n=int(input("Enter the size of list : "))
li=list()
for i in range(0,n):
    a=int(input("Enter the element : "))
    li.append(a)
print("Now we are going to convert all numbers to string")
result=list(map(lambda x:str(x),li))
print("The final result is : ",result)
