# Task 2: Student Grades
# A dictionary stores student names (keys) and their grades (values).
# The user can add a student, update a grade, or print all grades.

students = {
    "Aman": "B",
    "Priya": "A",
    "Rohit": "C",
}

while True:
    print("\n===== Student Grades Menu =====")
    print("1. Add a new student")
    print("2. Update a student's grade")
    print("3. Print all student grades")
    print("4. Exit")
    choice = input("Enter your choice (1-4): ")

    if choice == "1":
        name = input("Enter student name: ").strip().title()
        if name in students:
            print(f"{name} already exists. Use option 2 to update the grade.")
        else:
            grade = input("Enter grade: ").strip().upper()
            students[name] = grade
            print(f"Added {name} with grade {grade}.")

    elif choice == "2":
        name = input("Enter student name to update: ").strip().title()
        if name in students:
            grade = input(f"Enter new grade for {name}: ").strip().upper()
            old = students[name]
            students[name] = grade
            print(f"Updated {name}: {old} -> {grade}.")
        else:
            print(f"{name} not found. Use option 1 to add the student.")

    elif choice == "3":
        if students:
            print("\nName       Grade")
            print("----------------")
            for name, grade in students.items():
                print(f"{name:<10} {grade}")
            print(f"Total students: {len(students)}")
        else:
            print("No students yet.")

    elif choice == "4":
        print("Goodbye!")
        break

    else:
        print("Invalid choice! Please enter 1, 2, 3 or 4.")
