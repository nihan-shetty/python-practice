def palindrome(i,j,s):
    if i>=j:
        return True
    if s[i]==s[j]:
        return palindrome(i+1,j-1,s)
    else:
        return False
s=input("Enter a string : ")
found = palindrome(0,len(s)-1,s)
if found:
    print("Palindrome")
else:
    print("Not Palindrome")