num1 = "111"
num2 = "11"
n1 = len(num1)
n2 = len(num2)
carry = 0
add = 0
sum = 0
result = ""
while 0 < n1:
    
    if 0 < n2:
        sum = int(num1[n1-1]) + int(num2[n2-1])
        if len(str(sum)) > 1:
            sum = str(sum)
            carry = sum[0]
            result = sum[1:]
        else:
            result = sum
    else:
        sum = num1[n1-1]
        add = int(sum) +  int(carry)
        result = str(add)  + result
        carry = 0
    n1 = n1-1
    n2 = n2-1
print(result)
