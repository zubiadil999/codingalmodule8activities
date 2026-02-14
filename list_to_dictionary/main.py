names = []
marks = []

n = int(input("Enter number of students: "))

# Taking names
for i in range(n):
    name = input("Enter student name: ")
    names.append(name)

# Taking marks
for i in range(n):
    mark = int(input("Enter marks: "))
    marks.append(mark)

# Converting list to dictionary
student_dict = dict(zip(names, marks))

print("\nFinal Dictionary:")
print(student_dict)
