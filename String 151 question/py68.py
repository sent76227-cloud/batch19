''' 68 Count the sum of digits present in a string. 
S = "a1b2c3" 
6 (1+2+3) '''
s = input("Enter sting: ")
sum = 0
for i in s:
    if i >= "0" and i <= "9" :
        sum = sum + int(i)
print(sum)
