from functools import reduce
n=int(input("Enter the size of list : "))
li=list()
for i in range(0,n):
    a=int(input("Enter the elements : "))
    li.append(a)
print("Now we are going to multiply all elements of list")
result=reduce(lambda x,y:x*y,li)
print("The final result is : ",result)