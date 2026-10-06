'''

4. Count Lines, Words and Characters in a File

A content management company wants to analyze the size of a text document.

Write a Python program that reads a file named "article.txt" and displays:

1. Total number of lines
2. Total number of words
3. Total number of characters

Input File: article.txt

Python is easy to learn.
Python is powerful.
Python is widely used in industry.

Expected Output:

Total Lines: 3
Total Words: 14
Total Characters: <calculate based on file content>
'''
count_lines = 0
count_words = 0
count_charaters = 0
with open('article.txt', 'r') as f:
    data = f.readlines()
    for line in data:
        if line.strip():
            words = line.split()
            count_lines = count_lines+ 1
            count_words = count_words + len(words)
            for chr in range(len(line.split())):
                count_charaters = count_charaters + len(words[chr])
        
        

print("Total lines : ",count_lines)
print("Total Words: ",count_words)
print("Total characters: ",count_charaters)
