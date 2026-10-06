'''74 Find the longest substring without repeating characters.
S = "abcabcbb" 
"abc"
'''
s = input("Enter sting: ")
log = ""
for i in range(0,len(s)):
    
    for j in range(i,len(s)):
        
        sub = s[i:j]
        
        count = 0
        seen = ""
        for k in sub:
            if k in seen:
                count+=1
                break
            seen +=k
        else:
            if len(sub)  > len(log):
                log = sub
print(log)
