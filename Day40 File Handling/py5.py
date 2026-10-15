'''
5. Count Vowels and Consonants
A language-learning application wants to analyze the characters used in a paragraph.

Write a Python program that reads a file named "paragraph.txt" and counts:

1. Total number of vowels
2. Total number of consonants

Ignore numbers, spaces and special characters.

Input File: paragraph.txt

Python Programming is Interesting.

Expected Output:

Total Vowels: <display count>
Total Consonants: <display count>

---
'''
with open('paragraph.txt' , 'w') as f:
    f.write('Python Programming is Interesting.')

vovel= 0
consonalt = 0


with open('paragraph.txt' , 'r') as f:
    data = f.readlines()
    for i in data:
        words = i.split()
        for j in words:
            for z in j:
                if z.isalpha():
                    if z in "aeiou":
                        vovel = vovel + 1
                    else:
                        consonalt = consonalt + 1

            
print("Total Vovel: ",vovel)
print("Total consonat: ",consonalt)
