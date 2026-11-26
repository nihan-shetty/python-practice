def diff(n,Esum,Osum):
    digit = n%10
    if n==0:
        return
    elif digit%2==0:
        Esum[0]+=digit
    else:
        Osum[0]+=digit
    diff(n//10,Esum,Osum)
        
n=int(input("Enter a number : "))
Esum=[0]
Osum=[0]
diff(n,Esum,Osum)
print("Even digit sum : ",Esum[0])
print("Odd digit sum : ",Osum[0])
difference=Esum[0]-Osum[0]
print("Difference : ",difference)