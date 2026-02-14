music_club = set()
art_club = set()

n1 = int(input("Enter number of students in Music Club: "))
for i in range(n1):
    name = input("Enter name: ")
    music_club.add(name)

n2 = int(input("\nEnter number of students in Art Club: "))
for i in range(n2):
    name = input("Enter name: ")
    art_club.add(name)

# Intersection operation
common_members = music_club.intersection(art_club)

print("\nStudents in Both Clubs:")
print(common_members)
print("Total Common Members:", len(common_members))
