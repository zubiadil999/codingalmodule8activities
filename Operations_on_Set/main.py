cricket = set()
football = set()

n1 = int(input("Enter number of students in Cricket team: "))
for i in range(n1):
    name = input("Enter name: ")
    cricket.add(name)

n2 = int(input("\nEnter number of students in Football team: "))
for i in range(n2):
    name = input("Enter name: ")
    football.add(name)

while True:
    print("\n--- MENU ---")
    print("1. Show All Students (Union)")
    print("2. Students in Both Teams (Intersection)")
    print("3. Only Cricket Team")
    print("4. Only Football Team")
    print("5. Add Student to Cricket")
    print("6. Remove Student from Football")
    print("7. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        print("All Students:", cricket.union(football))

    elif choice == 2:
        print("Common Students:", cricket.intersection(football))

    elif choice == 3:
        print("Only Cricket:", cricket.difference(football))

    elif choice == 4:
        print("Only Football:", football.difference(cricket))

    elif choice == 5:
        name = input("Enter student name to add in Cricket: ")
        cricket.add(name)
        print("Updated Cricket Team:", cricket)

    elif choice == 6:
        name = input("Enter student name to remove from Football: ")
        football.discard(name)
        print("Updated Football Team:", football)

    elif choice == 7:
        print("Exiting Program...")
        break

    else:
        print("Invalid choice!")
