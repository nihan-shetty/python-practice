from functools import reduce
n=int(input("Enter the size of list : "))
li=list()
for i in range(0,n):
    a=input("Enter the string : ")
    li.append(a)
print("Now we are going to join all words of list")
result=reduce(lambda x,y:x+" "+y,li)
print("the final result is : ",result)