coding_event = set()
robotics_event = set()

n1 = int(input("Enter number of students in Coding Event: "))
for i in range(n1):
    name = input("Enter name: ")
    coding_event.add(name)

n2 = int(input("\nEnter number of students in Robotics Event: "))
for i in range(n2):
    name = input("Enter name: ")
    robotics_event.add(name)

# Union operation
all_participants = coding_event.union(robotics_event)

print("\nTotal Unique Participants:")
print(all_participants)
print("Total Count:", len(all_participants))
