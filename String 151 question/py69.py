'''69 Count how many times 'life' appears in a string.
S = "life is life"
2
'''
s = input("Enter sting: ")
x = s.split()
count = 0
for i in x:
    if i == "life":
        count+=1
print(count)