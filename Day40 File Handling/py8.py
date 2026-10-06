'''
8. Count Words Starting With a Particular Letter

A search engine wants to analyze words beginning with a particular character.

Write a Python program that:

1. Reads a file named "article.txt".
2. Accepts a character from the user.
3. Counts the number of words starting with that character.

Input File: article.txt

Python programming provides powerful features.
Programming helps developers build applications.

Sample Input:

Enter character: p

Expected Output:

Words starting with 'p': <display count>

---'''

with open('article03.txt','w') as f:
    f.write('''Python programming provides powerful features.
Programming helps developers build applications''')

check =  input("Enter character :")
count = 0
new = []
with open('article03.txt','r') as f:
    data = f.readlines()
    for line in data:
        words = line.split()
        for word in words:
            if check == word[0]:
                new.append(word)
print(f'''Words Starting with {check} : {new}''')
