'''1. Student Attendance Manager

A school wants to maintain the attendance of students in a text file named attendance.txt.

Each line contains:

RollNo,StudentName,Status

where Status is either Present or Absent.


Write a Python program to:

Accept attendance details for N students.
Store the details in attendance.txt.
Read the file and display:
Total students
Number of present students
Number of absent students
Attendance percentage
Sample Input
Enter number of students: 5

Enter Roll No: 101
Enter Student Name: Rahul
Enter Status: Present

Enter Roll No: 102
Enter Student Name: Priya
Enter Status: Absent

Enter Roll No: 103
Enter Student Name: Amit
Enter Status: Present

Enter Roll No: 104
Enter Student Name: Neha
Enter Status: Present

Enter Roll No: 105
Enter Student Name: Rohit
Enter Status: Absent
Expected Output
Attendance Report
-------------------------
Total Students: 5
Present Students: 3
Absent Students: 2
Attendance Percentage: 60.00%
'''
with open('attendance.txt', 'w') as f: 
    for i in range(5):
        roll_no = int(input("Emter roll number: "))
        student_name = input("Enter student name: ")
        status =  input("Present or Absent: ").lower()
        f.write(str(roll_no) + " " + student_name + " " + status + "\n")

print() 

count = 0
present  = 0
absent = 0
with open('attendance.txt', 'r') as f:
    f.seek(0)
    data =  f.readlines()
    for line in data:
        if line.strip():
            count = count+1
    for line in data:
        print(line)
        words = line.split()
        if words[2] == "absent":
            absent =  absent +1
        if words[2] == "present":
            present = present+1
    print("done")
    
percentage = (present/count)*100
print("Total Students: ",count)
print("Present Students: ",present)
print("Absent Students: ",absent)
print("Attendance Percentage: ",percentage,"%")
        
    
    


    