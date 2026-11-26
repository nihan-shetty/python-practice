s = input("Enter a string : ")
max_count=0
letter=''
for i in range(0,len(s)):
    count=0
    for j in range(0,len(s)):
        if(s[i]==s[j]):
            count+=1
    if(count>max_count):
        max_count=count
        letter=s[i]
print("Most Frequent Character : ",letter)
print("Frequency : ",max_count)