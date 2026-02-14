class Student:
    
    def __init__(self, name, roll_no):
        self.name = name
        self.roll_no = roll_no
        self.marks = {}  # Subject: Marks

    def input_marks(self):
        n = int(input(f"\nEnter number of subjects for {self.name}: "))
        for i in range(n):
            subject = input("Enter subject name: ")
            mark = int(input(f"Enter marks for {subject}: "))
            self.marks[subject] = mark

    def display_details(self):
        print(f"\nStudent Name: {self.name}")
        print(f"Roll No: {self.roll_no}")
        print("Subject Marks:")
        for sub, mark in self.marks.items():
            print(f"{sub}: {mark}")

    def calculate_total(self):
        return sum(self.marks.values())

    def calculate_average(self):
        if len(self.marks) == 0:
            return 0
        return sum(self.marks.values()) / len(self.marks)

    def check_result(self):
        avg = self.calculate_average()
        if avg >= 40:
            print("Result: Pass")
        else:
            print("Result: Fail")


# Creating student objects
student1 = Student("Aarav", 1)
student2 = Student("Riya", 2)

# Input marks
student1.input_marks()
student2.input_marks()

# Display details and result
for student in [student1, student2]:
    student.display_details()
    print("Total Marks:", student.calculate_total())
    print("Average Marks:", student.calculate_average())
    student.check_result()
