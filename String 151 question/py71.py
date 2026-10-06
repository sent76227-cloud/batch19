'''71 Print all substrings. 
S = "abc" 
"a, b, c, ab, bc, abc"'''
s = input("Enter sting: ")
for i in range(len(s)):
    
    
    for j in range(i,len(s)+1):
        print(s[i:j],end=" ")
