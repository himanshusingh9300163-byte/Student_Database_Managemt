student_Marks = {}



def add_student(name, marks):
    if name in student_Marks:
        print("Student already exists!")
    else:
        student_Marks[name] = marks
        print(f"Student '{name}' added with marks {marks}")

def get_student_marks(name):
    if name in student_Marks:
        print(f"{name}: {student_Marks[name]}")
    else:
        print("Student not found")

def remove_student(name):
    if name in student_Marks:
        del student_Marks[name]
        print("Student removed successfully")
    else:
        print("Student not found")

def update_student_marks(name, marks):
    if name in student_Marks:
        student_Marks[name] = marks
        print("Marks updated successfully")
    else:
        print("Student not found")

def display_all_students():
    print("\n--- Student List ---")
    if not student_Marks:
        print("No students available")
    else:
        for student, marks in student_Marks.items():
            print(f"{student}: {marks}")

def average_marks():
    if not student_Marks:
        print("No students available")
    else:
        avg = sum(student_Marks.values()) / len(student_Marks)
        print(f"Average Marks: {avg:.2f}")

def highest_marks():
    if not student_Marks:
        print("No students available")
    else:
        s = max(student_Marks, key=student_Marks.get)
        print(f"Highest Marks: {s} ({student_Marks[s]})")

def lowest_marks():
    if not student_Marks:
        print("No students available")
    else:
        s = min(student_Marks, key=student_Marks.get)
        print(f"Lowest Marks: {s} ({student_Marks[s]})")

def get_valid_marks():
    try:
        marks = float(input("Enter marks (0–100): "))
        if 0 <= marks <= 100:
            return marks
        else:
            print("Marks must be between 0 and 100")
            return None
    except ValueError:
        print("Invalid input! Enter numbers only.")
        return None

def main():
    while True:
        print("\n" * 3)   # pushes output downward
        print("===== Student Marks Management =====")
        print("1. Add Student")
        print("2. Get Student Marks")
        print("3. Remove Student")
        print("4. Update Student Marks")
        print("5. Display All Students")
        print("6. Average Marks")
        print("7. Highest Marks")
        print("8. Lowest Marks")
        print("9. Exit")

        choice = input("\nEnter choice (1-9): ")

        print("\n" * 2)

        if choice == '1':
            name = input("Enter name: ")
            marks = get_valid_marks()
            if marks is not None:
                add_student(name, marks)
            

        elif choice == '2':
            name = input("Enter name: ")
            get_student_marks(name)
            

        elif choice == '3':
            name = input("Enter name: ")
            remove_student(name)
            

        elif choice == '4':
            name = input("Enter name: ")
            marks = get_valid_marks()
            if marks is not None:
                update_student_marks(name, marks)
            

        elif choice == '5':
            display_all_students()
            

        elif choice == '6':
            average_marks()
            

        elif choice == '7':
            highest_marks()
            

        elif choice == '8':
            lowest_marks()
            

        elif choice == '9':
            print("Program exited successfully.")
            break

        else:
            print("Invalid choice!")
            

if __name__ == "__main__":
    main()
