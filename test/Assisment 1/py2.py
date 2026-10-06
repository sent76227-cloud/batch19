'''

2.
Step Difference Number Analyzer(3.5 marks)

A mathematics research center studies hidden patterns inside numbers.
For every entered number, the system compares adjacent digits step by step.

Write a program to:

Find the absolute difference between every pair of adjacent digits
Display all step differences
Find the sum of all step differences
Find the largest step difference
If the sum of step differences is divisible by the number of digits, print Balanced Number
Otherwise print Unbalanced Number

Use loops wherever required.

Input:
57294
Output:
Step Differences: 2 5 7 5
Sum = 19
Largest = 7
Unbalanced Number '''

    
n = input("Enter number: ")
for i in n:
    rev = n[::-1]
print(rev)
num = int(rev)
dig = 0
l = []
for i in range(0,len(rev)-1):
    dig1 = num%10
    for i in range(i,len(rev)):
        num = num//10
        dig2 = dig*10+ num%10
        break
    result = abs(dig2 - dig1)
    l.append(result)
print("Step difference: ",end= "")
for i in l:
    print(i ,end = " ")
print()
sum = 0
for i in l:
    sum = sum +i
print("Sum: ",sum)
lar = l[0]
for i in l:
    if i > lar:
        lar = i
print("Largest : ",lar)
count = 0
for i in l:
    if sum//i == 0:
        count+=1
if count == len(l):
    print("Balance  number: ")
else:
    print("Unbalance number: ")
        






