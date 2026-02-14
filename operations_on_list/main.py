students = []

# Taking 8 student names
for i in range(8):
    name = input("Enter student name: ")
    students.append(name)

while True:
    print("\n--- MENU ---")
    print("1. Add Student")
    print("2. Remove Student")
    print("3. Show First 3 Students")
    print("4. Sort List")
    print("5. Reverse List")
    print("6. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        new_name = input("Enter new student name: ")
        students.append(new_name)

    elif choice == 2:
        remove_name = input("Enter student name to remove: ")
        if remove_name in students:
            students.remove(remove_name)
        else:
            print("Student not found!")

    elif choice == 3:
        print("Top 3 Students:", students[:3])

    elif choice == 4:
        students.sort()
        print("Sorted List:", students)

    elif choice == 5:
        students.reverse()
        print("Reversed List:", students)

    elif choice == 6:
        print("Exiting Program...")
        break

    else:
        print("Invalid choice!")
