'''
7. Count Occurrence of a Particular Word

A company wants to analyze how frequently a particular keyword appears in a document.

Write a Python program that:

1. Reads a file named "article.txt".
2. Accepts a word from the user.
3. Counts how many times the given word occurs in the file.

Input File: article.txt

Python is simple.
Python is powerful.
Many developers use Python.
Python is popular.

Sample Input:

Enter word to search: Python

Expected Output:

Python occurs 4 times in the file.

---

'''
with open('article02.txt','w') as f:
    f.write('''Python is simple.
Python is powerful.
Many developers use Python
Python is popular.''')

check =  input("Enter word to search :")
count = 0
with open('article02.txt','r') as f:
    data = f.readlines()
    for line in data:
        words = line.split()
        for word in words:
            if check == word:
                count = count + 1
print(f'''{check} occurs {count} times in the file ''')
    
    