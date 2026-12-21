s = ")"
signs = {
    ")": "(",
    "}": "{",
    "]": "["
}
stack = []
for i in s:
    if i in "({[":
        stack.append(i)
    else:
        if len(stack) == 0:
            print("False")
        if stack[-1] == signs[i]:
            stack.pop()
        else:
            print("False")
print("True")      