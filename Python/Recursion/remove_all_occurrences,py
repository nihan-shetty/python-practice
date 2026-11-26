def rem(i,s,c):
    if i==len(s):
        return ""
    if s[i]!=c:
       return s[i]+rem(i+1,s,c)
    else:
        return rem(i+1,s,c)
    
s = input("Enter a string : ")
c = input("Enter a character to be removed in s : ")
result = rem(0,s,c)
print("Modified String : ",result)