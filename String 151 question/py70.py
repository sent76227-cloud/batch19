'''70 Compare the number of times 'the' and 'is' appear. 
S = "the cat is on the mat"
the: 2, is: 1 (theis)
'''
S = "the cat is on the mat"
x = S.split()
count_is = 0
count_the = 0
for i in x:
    if i == "the":
        count_the += 1
    elif i == "is":
        count_is += 1
print("the ",count_the)
print("is ",count_is)
    