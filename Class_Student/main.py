class Student:
    
    def __init__(self, name, roll_no, marks):
        self.name = name
        self.roll_no = roll_no
        self.marks = marks

    def display_details(self):
        print("\nStudent Details")
        print("Name:", self.name)
        print("Roll No:", self.roll_no)
        print("Marks:", self.marks)

    def check_result(self):
        if self.marks >= 40:
            print("Result: Pass")
        else:
            print("Result: Fail")


# Creating objects
student1 = Student("Aarav", 1, 75)
student2 = Student("Riya", 2, 35)

# Displaying details and result
student1.display_details()
student1.check_result()

student2.display_details()
student2.check_result()
