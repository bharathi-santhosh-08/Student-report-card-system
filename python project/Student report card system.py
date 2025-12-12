import os
import json

# --- Global Configuration ---
# File to store the student data persistently
DATA_FILE = "student_data.json"

# --- 1. Student Class Definition ---
class Student:
    """Represents a student with a name, roll number, and marks."""

    # Subject list for consistency
    SUBJECTS = ["Tamil", "English", "Maths", "Science", "Social"]
    PASS_MARK = 35  # Minimum mark to pass a subject

    def __init__(self, name, roll_number, marks=None):
        self.name = name
        self.roll_number = roll_number
        # Initialize marks dictionary if not provided
        self.marks = marks if marks is not None else {sub: 0 for sub in self.SUBJECTS}

    def calculate_total(self):
        """Calculates the total marks obtained by the student."""
        return sum(self.marks.values())

    def calculate_average(self):
        """Calculates the average marks."""
        total = self.calculate_total()
        return total / len(self.SUBJECTS)

    def get_grade(self):
        """Determines the overall letter grade based on the average."""
        avg = self.calculate_average()
        if avg >= 90:
            return "A+"
        elif avg >= 80:
            return "A"
        elif avg >= 70:
            return "B"
        elif avg >= 60:
            return "C"
        else:
            return "D (Fail)"

    def is_passed(self):
        """Checks if the student passed all subjects."""
        # A student passes if all marks are greater than or equal to the PASS_MARK
        return all(mark >= self.PASS_MARK for mark in self.marks.values())

    def display_report_card(self):
        """Prints a formatted report card to the console."""
        print("\n" + "=" * 40)
        print(f"|{'STUDENT REPORT CARD':^38}|")
        print("=" * 40)
        print(f"Name: {self.name:<32}")
        print(f"Roll No: {self.roll_number:<29}")
        print("-" * 40)
        print(f"|{'Subject':<15}|{'Marks':>20}|")
        print("-" * 40)
        for subject, mark in self.marks.items():
            status = "PASS" if mark >= self.PASS_MARK else "FAIL"
            print(f"|{subject:<15}|{mark:>17} ({status})|")
        print("-" * 40)
        print(f"|{'Total Marks:':<15}|{self.calculate_total():>20}|")
        print(f"|{'Average:':<15}|{self.calculate_average():>20.2f}|")
        print(f"|{'Overall Grade:':<15}|{self.get_grade():>20}|")
        print(f"|{'Result:':<15}|{'PASSED' if self.is_passed() else 'FAILED':>20}|")
        print("=" * 40 + "\n")


# --- 2. Data Storage and Management Functions ---

# Use a dictionary to store student objects, with roll_number as the key.
student_database = {}

# --- NEW FILE HANDLING FUNCTIONS ---

def save_data():
    """Saves the student_database to the DATA_FILE (JSON format)."""
    # Convert Student objects to a dictionary of data that can be serialized to JSON
    data_to_save = {}
    for roll, student_obj in student_database.items():
        data_to_save[roll] = {
            'name': student_obj.name,
            'roll_number': student_obj.roll_number,
            'marks': student_obj.marks
        }
    try:
        with open(DATA_FILE, 'w') as f:
            json.dump(data_to_save, f, indent=4)
        print("Data saved successfully.")
    except Exception as e:
        print(f"Error saving data: {e}")


def load_data():
    """Loads student data from the DATA_FILE and populates student_database."""
    if not os.path.exists(DATA_FILE):
        print("No previous data file found. Starting with an empty database.")
        return

    try:
        with open(DATA_FILE, 'r') as f:
            loaded_data = json.load(f)

        # Re-instantiate Student objects from the loaded data
        for roll_str, data in loaded_data.items():
            # Roll number key in JSON is a string, convert back to int for database key
            roll_int = int(roll_str)
            student_database[roll_int] = Student(
                name=data['name'],
                roll_number=data['roll_number'],
                marks=data['marks']
            )
        print(f"Successfully loaded {len(student_database)} student records.")
    except json.JSONDecodeError:
        print("Error: Could not decode JSON data from file.")
    except Exception as e:
        print(f"An unexpected error occurred during data loading: {e}")

# --- EXISTING UTILITY FUNCTIONS (Modified to handle file saving/loading) ---

def get_roll_number(prompt="Enter student Roll Number: "):
    """Helper function to get and validate a roll number."""
    while True:
        try:
            roll = int(input(prompt))
            return roll
        except ValueError:
            print("Invalid input. Please enter a numerical Roll Number.")


def add_student():
    """Adds a new student to the database and saves data."""
    print("--- Add New Student ---")
    name = input("Enter student name: ").strip().title()
    roll_number = get_roll_number("Enter unique Roll Number: ")

    if roll_number in student_database:
        print(f"Error: Roll Number {roll_number} already exists.")
        input("Press Enter to continue...")
        return

    # Input marks for all subjects (... no change in mark input logic ...)
    marks = {}
    print("\nEnter marks for the following subjects (0-100):")
    for subject in Student.SUBJECTS:
        while True:
            try:
                mark = int(input(f"{subject}: "))
                if 0 <= mark <= 100:
                    marks[subject] = mark
                    break
                else:
                    print("Marks must be between 0 and 100.")
            except ValueError:
                print("Invalid input. Please enter a numerical mark.")

    new_student = Student(name, roll_number, marks)
    student_database[roll_number] = new_student
    save_data()  # Save after adding
    print(f"\nStudent '{name}' (Roll No: {roll_number}) added successfully! 🎉")
    input("Press Enter to continue...")


def display_single_report():
    """Displays the report card for a single student."""
    print("--- View Student Report Card ---")
    roll_number = get_roll_number()

    student = student_database.get(roll_number)
    if student:
        student.display_report_card()
    else:
        print(f"Error: Student with Roll Number {roll_number} not found.")

    input("Press Enter to continue...")


def display_all_students():
    """Displays a summary table of all students in the database."""
    if not student_database:
        print("The student database is currently empty.")
        input("Press Enter to continue...")
        return

    print("--- All Student Summaries ---")
    print("=" * 70)
    print(f"|{'Roll No':<10}|{'Name':<20}|{'Total Marks':<15}|{'Average':<10}|{'Result':<8}|")
    print("=" * 70)

    # Sort students by Roll Number for consistent display
    sorted_students = sorted(student_database.values(), key=lambda s: s.roll_number)

    for student in sorted_students:
        result = "Pass" if student.is_passed() else "Fail"
        print(
            f"|{student.roll_number:<10}|{student.name:<20}|{student.calculate_total():<15}|{student.calculate_average():<10.2f}|{result:<8}|")

    print("=" * 70)
    input("Press Enter to continue...")


def update_student_marks():
    """Updates the marks for an existing student and saves data."""
    print("--- Update Student Marks ---")
    roll_number = get_roll_number()

    student = student_database.get(roll_number)
    if not student:
        print(f"Error: Student with Roll Number {roll_number} not found.")
        input("Press Enter to continue...")
        return

    print(f"Updating marks for: {student.name} (Roll No: {roll_number})")

    # Input new marks for all subjects (.. no change in mark input logic ...)
    new_marks = {}
    print("\nEnter NEW marks for the following subjects (0-100):")
    for subject in Student.SUBJECTS:
        while True:
            try:
                current_mark = student.marks.get(subject, 0)
                mark = input(f"{subject} (Current: {current_mark}): ")
                if not mark:  # Allow skipping by pressing Enter
                    new_marks[subject] = current_mark
                    break

                mark = int(mark)
                if 0 <= mark <= 100:
                    new_marks[subject] = mark
                    break
                else:
                    print("Marks must be between 0 and 100.")
            except ValueError:
                print("Invalid input. Please enter a numerical mark or leave blank to skip.")

    student.marks = new_marks
    save_data()  # Save after updating
    print(f"\nMarks for {student.name} updated successfully! ✅")
    input("Press Enter to continue...")


def delete_student_record():
    """Deletes a student record from the database and saves data."""
    print("--- Delete Student Record ---")
    roll_number = get_roll_number()

    if roll_number in student_database:
        student_name = student_database[roll_number].name
        del student_database[roll_number]
        save_data()  # Save after deleting
        print(f"Student '{student_name}' (Roll No: {roll_number}) deleted successfully. 🗑️")
    else:
        print(f"Error: Student with Roll Number {roll_number} not found.")

    input("Press Enter to continue...")

# --- 3. Main Menu and Program Execution ---

def main_menu():
    """The main application loop and menu display."""
    # Load data at the start of the program
    load_data()

    while True:
        print("=" * 40)
        print("|{:^38}|".format("STUDENT REPORT CARD SYSTEM"))
        print("=" * 40)
        print("1. Add New Student Record")
        print("2. View Student Report Card (Single)")
        print("3. View All Student Summaries")
        print("4. Update Student Marks")
        print("5. Delete Student Record")
        print("6. Exit")
        print("=" * 40)

        choice = input("Enter your choice (1-6): ").strip()

        if choice == '1':
            add_student()
        elif choice == '2':
            display_single_report()
        elif choice == '3':
            display_all_students()
        elif choice == '4':
            update_student_marks()
        elif choice == '5':
            delete_student_record()
        elif choice == '6':
            print("\nThank you for using the Student Report Card System. Goodbye! 👋")
            break  # Data is saved in the individual functions, so no need for a final save here
        else:
            print("\nInvalid choice. Please enter a number between 1 and 6.")
            input("Press Enter to try again...")

if __name__ == "__main__":
    main_menu()