def is_even(i,l1,l5):
    if i==len(l1):
        return l5
    if l1[i]%2==0:
        l5.append(l1[i])
    return is_even(i+1,l1,l5)

def is_positive(i,l1,l5):
    if i==len(l1):
        return l5
    if l1[i]>0:
        l5.append(l1[i])
    return is_positive(i+1,l1,l5)

def is_greater(i,l1,l5):
    if i==len(l1):
        return l5
    if l1[i]>50:
        l5.append(l1[i])
    return is_greater(i+1,l1,l5)

def filter_numbers(callback,l1,l5):
    return callback(0,l1,l5)

l1=list()
n=int(input("Enter the size of list : "))
for i in range(0,n):
    b=int(input("Enter a number : "))
    l1.append(b)
l2=list()
l3=list()
l4=list()
print("Even numbers : ",filter_numbers(is_even,l1,l2))
print("Positive numbers : ",filter_numbers(is_positive,l1,l3))
print("Numbers greater than 50 : ",filter_numbers(is_greater,l1,l4))