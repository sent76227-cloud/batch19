'''73 Find the longest palindromic substring. 
S = "babad" 
"bab" (or "aba")
'''
s = input("Enter sting: ")
hig = 0
result = ""
for i in range(0,len(s)):
    for j in range(i,len(s)):
        x = s[i:j]
        rev = x[::-1]
        
        if x == rev and len(x )> 1:
            if len(x) > hig:
                hig = len(x)
                result = x
print(result)
            
            