n=int(input("Enter the size of list : "))
li=list()
for i in range(0,n):
    a=input("Enter the string : ")
    li.append(a)
print("Now we are going to convert string to uppercase")
result=list(map(lambda x:x.upper(),li))
print("The final result is : ",result)