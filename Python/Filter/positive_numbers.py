n=int(input("Enter the size of list : "))
li=list()
for i in range(0,n):
    a=int(input("Enter the element : "))
    li.append(a)
print("Now we are going to filter the positive elements")
result=list(filter(lambda x:x>0,li))
print("The final result is :",result)