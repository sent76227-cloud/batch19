'''72 Print all substrings of length n. 
S = "abc", 
n = 2 "ab, bc"
'''
s = input("Enter sting: ")
for i in range(0,len(s)//2+1):
   x = s[i:i+2]
   print(x,end=" ")
