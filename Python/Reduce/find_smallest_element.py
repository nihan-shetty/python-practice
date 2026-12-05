from functools import reduce
n=int(input("Enter the size of list : "))
li=list()
for i in range(0,n):
    a=int(input("Enter the element : "))
    li.append(a)
print("Now we are going to find smallest element in list")
result=reduce(lambda x,y:x if x<y else y,li)
print("The final result is : ",result)