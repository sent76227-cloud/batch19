'''54Replace all duplicate characters with '$'.
example: 
S = "hello" 
"he$lo"'''
s = input("Enter string: ")
seen = set()
result = ""
for character in s:
    if character in seen:
        result += "$"
    else:
        seen.add(character)
        result += character
print(result)
            