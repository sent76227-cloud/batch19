'''
Enter your choice: 2

Enter number of elements: 6

Enter elements:
2
3
1
2
4
3

Enter target: 7

=>Expected Output

List: [2, 3, 1, 2, 4, 3]
Target: 7

Minimum size subarray: 2

Explanation:

[4, 3] → Sum = 7
Length = 2
'''
def minsub(target,l):
    min=len(l)
    for i in range(len(l)):
        for j in range(i,len(l)+1):
            sub=l[i:j]
            sum=0
            for k in sub:
                sum+=k    
            if sum==target:
                if len(sub)<min:
                    min=len(sub)
    return min