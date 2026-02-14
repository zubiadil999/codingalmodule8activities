class Student:
    
    def __init__(self, name, roll_no, marks):
        # Constructor
        self.name = name
        self.roll_no = roll_no
        self.marks = marks
        print(f"Student object created for {self.name}")

    def display_details(self):
        print("\nStudent Details")
        print("Name:", self.name)
        print("Roll No:", self.roll_no)
        print("Marks:", self.marks)

    def __del__(self):
        # Destructor
        print(f"Student object for {self.name} is deleted")


# Creating student objects
student1 = Student("Aarav", 1, 85)
student2 = Student("Riya", 2, 75)

# Display details
student1.display_details()
student2.display_details()

# Deleting student1
del student1

# Remaining objects
print("\nRemaining objects:")
student2.display_details()
