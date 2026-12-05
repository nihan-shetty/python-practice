n=int(input("Enter the size of list : "))
li=list()
for i in range(0,n):
    a=input("Enter the string : ")
    li.append(a)
b=int(input("Enter the size of elements in resulting list must be greater than : "))
print("Now we are going to filter the string")
result=list(filter(lambda x:len(x)>b,li))
print("The final result is : ",result)