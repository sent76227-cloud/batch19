import json, os

def load_students(path):
    if not os.path.exists(path): return []
    try:
        with open(path,'r',encoding='utf-8') as f: data=json.load(f); return data if isinstance(data,list) else []
    except (json.JSONDecodeError,OSError): return []

def save_students(path,students):
    folder=os.path.dirname(path)
    if folder and not os.path.exists(folder): os.makedirs(folder)
    with open(path,'w',encoding='utf-8') as f: json.dump(students,f,indent=4,ensure_ascii=False)
'''

INSERT INTO employee (employee_code, employee_name, age, number_of_children,experience_months, salary, performance_score, department_id,employee_status, skills, gender, date_of_birth, joining_date,login_time, interview_datetime, birth_year, is_active,short_note, employee_description, training_history, employee_profile)VALUES('EMP001', 'Rahul Sharma', 25, 0, 24, 35000.00, 8.5, 101,
'active', 'java,python,mysql', 'male', '2001-02-15', '2024-01-10',
'09:00:00', '2024-01-05 10:30:00', 2001, 'yes',
'Good performer', 'Backend developer with Java skills', 'Java and SQL training', 'Profile of Rahul Sharma'),

('EMP002', 'Priya Verma', 27, 1, 48, 55000.00, 9.2, 102,
'active', 'python,aws', 'female', '1999-05-20', '2022-06-15',
'09:15:00', '2022-06-10 11:00:00', 1999, 'yes',
'Team leader', 'Python developer with cloud knowledge', 'Python and AWS training', 'Profile of Priya Verma'),

('EMP003', 'Amit Patel', 23, 0, 12, 28000.00, 7.5, 101,
'active', 'java,mysql', 'male', '2003-03-12', '2025-04-01',
'09:30:00', '2025-03-25 12:00:00', 2003, 'yes',
'Quick learner', 'Junior software developer', 'Java basics training', 'Profile of Amit Patel'),

('EMP004', 'Neha Singh', 29, 2, 72, 68000.00, 9.0, 103,
'active', 'react,python,aws', 'female', '1997-07-08', '2020-08-17',
'08:45:00', '2020-08-10 14:00:00', 1997, 'yes',
'Senior developer', 'Frontend and cloud development expert', 'React and AWS training', 'Profile of Neha Singh'),

('EMP005', 'Vikas Yadav', 26, 0, 36, 42000.00, 8.0, 104,
 'inactive', 'mysql,python', 'male', '2000-01-25', '2023-02-20',
 '10:00:00', '2023-02-15 09:30:00', 2000, 'no',
 'On leave', 'Database developer with Python experience', 'MySQL training', 'Profile of Vikas Yadav'),

('EMP006', 'Anjali Gupta', 24, 0, 18, 32000.00, 8.7, 102,
 'active', 'python,react', 'female', '2002-09-14', '2024-07-01',
 '09:10:00', '2024-06-25 10:00:00', 2002, 'yes',
 'Creative thinker', 'Frontend developer with Python skills', 'React development training', 'Profile of Anjali Gupta'),

('EMP007', 'Rohit Jain', 31, 2, 96, 85000.00, 9.5, 103,
 'active', 'java,aws,mysql', 'male', '1995-04-19', '2018-05-14',
 '08:30:00', '2018-05-05 15:30:00', 1995, 'yes',
 'Senior engineer', 'Experienced software engineer', 'Cloud and Java training', 'Profile of Rohit Jain'),

('EMP008', 'Sneha Mishra', 22, 0, 6, 25000.00, 7.8, 101,
 'active', 'java,python', 'female', '2004-06-11', '2026-01-05',
 '09:45:00', '2025-12-20 11:30:00', 2004, 'yes',
 'Fresher', 'Entry-level software developer', 'Core Java training', 'Profile of Sneha Mishra'),

('EMP009', 'Karan Mehta', 28, 1, 60, 60000.00, 8.9, 104,
 'active', 'react,mysql,aws', 'male', '1998-08-22', '2021-09-13',
 '09:20:00', '2021-09-01 13:00:00', 1998, 'yes',
 'Reliable employee', 'Full stack web developer', 'React and database training', 'Profile of Karan Mehta'),

('EMP010', 'Pooja Tiwari', 30, 2, 84, 72000.00, 9.1, 102,
 'active', 'python,aws,mysql', 'female', '1996-11-03', '2019-03-18',
 '08:50:00', '2019-03-10 10:45:00', 1996, 'yes',
 'Excellent mentor', 'Senior Python developer', 'Advanced Python training', 'Profile of Pooja Tiwari'),

('EMP011', 'Deepak Soni', 25, 0, 30, 38000.00, 7.2, 101,
 'inactive', 'java,mysql', 'male', '2001-10-17', '2023-11-06',
 '10:15:00', '2023-10-28 12:30:00', 2001, 'no',
 'Needs improvement', 'Java developer with database skills', 'SQL training', 'Profile of Deepak Soni'),

('EMP012', 'Kavita Rao', 27, 1, 54, 58000.00, 8.8, 103,
 'active', 'react,aws', 'female', '1999-12-09', '2021-12-01',
 '09:05:00', '2021-11-20 09:45:00', 1999, 'yes',
 'Problem solver', 'Frontend engineer with cloud knowledge', 'React and cloud training', 'Profile of Kavita Rao'),

('EMP013', 'Arjun Thakur', 32, 2, 108, 95000.00, 9.7, 104,
 'active', 'java,python,mysql,aws', 'male', '1994-03-28', '2017-04-10',
 '08:20:00', '2017-04-01 14:30:00', 1994, 'yes',
 'Technical expert', 'Lead engineer with extensive experience', 'Advanced Java and AWS training', 'Profile of Arjun Thakur'),

('EMP014', 'Simran Kaur', 23, 0, 9, 27000.00, 8.1, 102,
 'active', 'react,mysql', 'female', '2003-12-16', '2025-10-06',
 '09:40:00', '2025-09-25 11:15:00', 2003, 'yes',
 'Hardworking', 'Junior frontend developer', 'HTML CSS and React training', 'Profile of Simran Kaur'),

('EMP015', 'Mohit Chouhan', 29, 1, 66, 65000.00, 8.6, 103,
 'active', 'python,java,aws', 'male', '1997-01-30', '2020-11-23',
 '08:55:00', '2020-11-15 16:00:00', 1997, 'yes',
 'Experienced employee', 'Backend developer with cloud skills', 'Python and Java training', 'Profile of Mohit Chouhan');






'''
