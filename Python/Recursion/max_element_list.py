def largest(p,i,a):
    if i==len(a):
        return p
    if a[i]>p:
        return largest(a[i],i+1,a)
    else:
        return largest(p,i+1,a)
a=list()
n=int(input("Enter the size of list : "))
for i in range(0,n):
    b=int(input("Enter the element : "))
    a.append(b)
large=largest(a[0],1,a)
print("Maximum element : ",large)