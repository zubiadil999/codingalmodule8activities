students = {}

# Taking initial 5 student records
for i in range(5):
    name = input("Enter student name: ")
    marks = int(input("Enter marks: "))
    students[name] = marks

while True:
    print("\n--- MENU ---")
    print("1. Add Student")
    print("2. Update Marks")
    print("3. Delete Student")
    print("4. Display All Records")
    print("5. Show Highest Marks")
    print("6. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        name = input("Enter student name: ")
        marks = int(input("Enter marks: "))
        students[name] = marks

    elif choice == 2:
        name = input("Enter student name to update: ")
        if name in students:
            marks = int(input("Enter new marks: "))
            students[name] = marks
        else:
            print("Student not found!")

    elif choice == 3:
        name = input("Enter student name to delete: ")
        if name in students:
            del students[name]
        else:
            print("Student not found!")

    elif choice == 4:
        print("Student Records:")
        for key, value in students.items():
            print(key, ":", value)

    elif choice == 5:
        highest = max(students.values())
        for key, value in students.items():
            if value == highest:
                print("Topper:", key, "-", value)

    elif choice == 6:
        print("Exiting Program...")
        break

    else:
        print("Invalid choice!")
