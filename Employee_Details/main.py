from abc import ABC, abstractmethod

# Abstract Class
class Employee(ABC):
    
    def __init__(self, name, emp_id, salary):
        self.name = name
        self.emp_id = emp_id
        self.salary = salary

    @abstractmethod
    def display_details(self):
        pass


# Subclass Manager
class Manager(Employee):
    
    def __init__(self, name, emp_id, salary, department):
        super().__init__(name, emp_id, salary)
        self.department = department

    def display_details(self):
        print(f"\nManager Details:")
        print("Name:", self.name)
        print("Employee ID:", self.emp_id)
        print("Salary:", self.salary)
        print("Department:", self.department)


# Subclass Developer
class Developer(Employee):
    
    def __init__(self, name, emp_id, salary, programming_language):
        super().__init__(name, emp_id, salary)
        self.programming_language = programming_language

    def display_details(self):
        print(f"\nDeveloper Details:")
        print("Name:", self.name)
        print("Employee ID:", self.emp_id)
        print("Salary:", self.salary)
        print("Programming Language:", self.programming_language)


# ====== Demo ======
manager1 = Manager("Aarav", 101, 80000, "HR")
developer1 = Developer("Riya", 102, 60000, "Python")

# Display details
manager1.display_details()
developer1.display_details()
