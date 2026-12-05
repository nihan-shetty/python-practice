n=int(input("Enter the size of list : "))
li=list()
for i in range(0,n):
    a=input("Enter the string : ")
    li.append(a)
print("Now we are going to write length of string in a list")
result=list(map(lambda x:len(x),li))
print("The final result is : ",result)