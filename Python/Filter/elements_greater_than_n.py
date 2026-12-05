n=int(input("Enter the size of list : "))
li=list()
for i in range(0,n):
    a=int(input("Enter the element : "))
    li.append(a)
b=int(input("Enter the element resulting list elements will be greater than it : "))
print("Now we are going to filter the list")
result=list(filter(lambda x:x>b,li))
print("The final result is : ",result)