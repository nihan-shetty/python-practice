def count(i,a,eCount,oCount):
    if i==len(a):
        return eCount,oCount
    elif a[i]%2==0:
        return count(i+1,a,eCount+1,oCount)
    else:
        return count(i+1,a,eCount,oCount+1)
a=list()
n=int(input("Enter the size of list : "))
for i in range(0,n):
    b=int(input("Enter the number : "))
    a.append(b)
eCount=0
oCount=0
even,odd=count(0,a,eCount,oCount)
print("Even count : ",even)
print("Odd count : ",odd)