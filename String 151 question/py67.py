'''
67. Count how many times a substring appears. 
S = "abab", 
Sub = "ab" 
- 2
'''
s = input("Enter stringg: ")
sub=  input("Enter sub-string: ")
count = 0
for i in range(0,len(s)//2+1):
    check = s[i:i+len(sub)]
    if check == sub:
        count = count+1
print(count)
        
            