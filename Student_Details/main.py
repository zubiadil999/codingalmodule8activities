from abc import ABC, abstractmethod

# Abstract class
class Student(ABC):
    
    def __init__(self, name, roll_no):
        self.name = name
        self.roll_no = roll_no

    @abstractmethod
    def display_details(self):
        pass


# Subclass HighSchoolStudent
class HighSchoolStudent(Student):
    
    def __init__(self, name, roll_no, grade):
        super().__init__(name, roll_no)
        self.grade = grade

    def display_details(self):
        print(f"\nHigh School Student Details:")
        print("Name:", self.name)
        print("Roll No:", self.roll_no)
        print("Grade:", self.grade)


# Subclass CollegeStudent
class CollegeStudent(Student):
    
    def __init__(self, name, roll_no, course):
        super().__init__(name, roll_no)
        self.course = course

    def display_details(self):
        print(f"\nCollege Student Details:")
        print("Name:", self.name)
        print("Roll No:", self.roll_no)
        print("Course:", self.course)


# ====== Demo ======
student1 = HighSchoolStudent("Aarav", 1, "9th Grade")
student2 = CollegeStudent("Riya", 101, "Computer Science")

# Display details
student1.display_details()
student2.display_details()
