'''
6. Find the Longest Word

A document-processing application needs to identify the longest word in a text document.

Write a Python program that reads a file named "article.txt" and finds the longest word in the file.

Input File: article.txt

Python programming language is powerful.
Developers use Python for application development.

Expected Output:

Longest Word: programming
Length: 11

---
'''
with open("article01.txt", 'w') as f:
    f.write('''Python programming language is powerful.
Developers use Python for application development''')
longest_len = -1
longgest_word = ""
with open("article01.txt", 'r') as f:
    data = f.readlines()

    for i in data: 
        words = i.split()
        
        for word  in words:

           if z.isalpha():
               if  len(word) > longest_len :
                  longest_len = len(word)
                  longgest_word = word

                
print("Length",longest_len)
print("Logest Word:",longgest_word)