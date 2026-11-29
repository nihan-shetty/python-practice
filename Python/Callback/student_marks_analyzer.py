def is_pass(l1,l2,i):
    if i==len(l1):
        return l2
    if l1[i]>=40:
        l2.append(l1[i])
    return is_pass(l1,l2,i+1)

def is_distinction(l1,l3,i):
    if i==len(l1):
        return l3
    if l1[i]>=75:
        l3.append(l1[i])
    return is_distinction(l1,l3,i+1)

def is_topper(l1,l4,i):
    if i==len(l1):
        return l4
    if l1[i]>=90:
        l4.append(l1[i])
    return is_topper(l1,l4,i+1)

def analyze(callback,l1):
    return callback(l1,[],0)

l1=list()
n=int(input("Enter the size of list : "))
print("Enter the elements as marks of students")
for i in range(0,n):
    b=int(input("Enter the mark : "))
    l1.append(b)
print("Passed : ",analyze(is_pass,l1))
print("Distinction : ",analyze(is_distinction,l1))
print("Topper : ",analyze(is_topper,l1))