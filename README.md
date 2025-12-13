📘 Student Report Card System (Python + JSON Storage)

A simple and efficient Student Report Card Management System built using Python.
This project allows you to add, update, delete, view, and store student records in a JSON file for permanent data storage.

🚀 Features

➕ Add new student records
📄 View all students
📝 Update existing student details
❌ Delete a student record
💾 Stores all data in a JSON file
📊 Calculates total marks & percentage
📁 Simple menu-driven program
🧮 Error-handling for invalid input

🛠️ Tech Stack

Python 3
JSON (for data storage)

Output:

Successfully loaded 4 student records.
========================================
|      STUDENT REPORT CARD SYSTEM      |
========================================
1. Add New Student Record
2. View Student Report Card (Single)
3. View All Student Summaries
4. Update Student Marks
5. Delete Student Record
6. Exit
========================================
Enter your choice (1-6): 1
--- Add New Student ---
Enter student name: Bharathi
Enter unique Roll Number: 4007

Enter marks for the following subjects (0-100):
Tamil: 90
English: 89
Maths: 78
Science: 67
Social: 90
Data saved successfully.

Student 'Bharathi' (Roll No: 4007) added successfully! 🎉
Press Enter to continue...yes
========================================
|      STUDENT REPORT CARD SYSTEM      |
========================================
1. Add New Student Record
2. View Student Report Card (Single)
3. View All Student Summaries
4. Update Student Marks
5. Delete Student Record
6. Exit
========================================
Enter your choice (1-6): 2
--- View Student Report Card ---
Enter student Roll Number: 4007

========================================
|         STUDENT REPORT CARD          |
========================================
Name: Bharathi                        
Roll No: 4007                         
----------------------------------------
|Subject        |               Marks|
----------------------------------------
|Tamil          |               90 (PASS)|
|English        |               89 (PASS)|
|Maths          |               78 (PASS)|
|Science        |               67 (PASS)|
|Social         |               90 (PASS)|
----------------------------------------
|Total Marks:   |                 414|
|Average:       |               82.80|
|Overall Grade: |                   A|
|Result:        |              PASSED|
========================================

Press Enter to continue...yes
========================================
|      STUDENT REPORT CARD SYSTEM      |
========================================
1. Add New Student Record
2. View Student Report Card (Single)
3. View All Student Summaries
4. Update Student Marks
5. Delete Student Record
6. Exit
========================================
Enter your choice (1-6): 3
--- All Student Summaries ---
======================================================================
|Roll No   |Name                |Total Marks    |Average   |Result  |
======================================================================
|1         |Bharathi            |369            |73.80     |Pass    |
|2         |Balaji              |316            |63.20     |Fail    |
|4         |Santhosh            |324            |64.80     |Fail    |
|4007      |Bharathi            |414            |82.80     |Pass    |
|20006     |Bharathi            |245            |49.00     |Fail    |
======================================================================
Press Enter to continue...yes
========================================
|      STUDENT REPORT CARD SYSTEM      |
========================================
1. Add New Student Record
2. View Student Report Card (Single)
3. View All Student Summaries
4. Update Student Marks
5. Delete Student Record
6. Exit
========================================
Enter your choice (1-6): 4
--- Update Student Marks ---
Enter student Roll Number: 4007
Updating marks for: Bharathi (Roll No: 4007)

Enter NEW marks for the following subjects (0-100):
Tamil (Current: 90): 95
English (Current: 89): 89
Maths (Current: 78): 78
Science (Current: 67): 90
Social (Current: 90): 99
Data saved successfully.

Marks for Bharathi updated successfully! ✅
Press Enter to continue...yes
========================================
|      STUDENT REPORT CARD SYSTEM      |
========================================
1. Add New Student Record
2. View Student Report Card (Single)
3. View All Student Summaries
4. Update Student Marks
5. Delete Student Record
6. Exit
========================================
Enter your choice (1-6): 5
--- Delete Student Record ---
Enter student Roll Number: 4007
Data saved successfully.
Student 'Bharathi' (Roll No: 4007) deleted successfully. 🗑️
Press Enter to continue...yes
========================================
|      STUDENT REPORT CARD SYSTEM      |
========================================
1. Add New Student Record
2. View Student Report Card (Single)
3. View All Student Summaries
4. Update Student Marks
5. Delete Student Record
6. Exit
========================================
Enter your choice (1-6): 6

Thank you for using the Student Report Card System. Goodbye! 👋

Process finished with exit code 0

