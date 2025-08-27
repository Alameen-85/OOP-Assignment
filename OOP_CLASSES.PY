# main.py
# OOP Assignment: Demonstration of Classes, Inheritance, and Encapsulation in Python

# Parent class
class Person:
    """
    Represents a general person with name and age.
    Demonstrates encapsulation with private attributes.
    """
    def __init__(self, name, age):
        self.__name = name      # private attribute
        self.__age = age        # private attribute

    # Getter for name
    def get_name(self):
        return self.__name

    # Setter for name
    def set_name(self, name):
        self.__name = name

    # Getter for age
    def get_age(self):
        return self.__age

    # Setter for age
    def set_age(self, age):
        if age > 0:
            self.__age = age
        else:
            print("Age must be positive.")

    # Method to display basic information
    def display_info(self):
        print(f"Name: {self.__name}, Age: {self.__age}")


# Child class: Student inherits from Person
class Student(Person):
    """
    Represents a student with a student ID.
    Demonstrates inheritance and method overriding.
    """
    def __init__(self, name, age, student_id):
        super().__init__(name, age)   # inherit name and age from Person
        self.__student_id = student_id

    # Getter for student ID
    def get_student_id(self):
        return self.__student_id

    # Setter for student ID
    def set_student_id(self, student_id):
        self.__student_id = student_id

    # Overriding display_info method
    def display_info(self):
        print(f"Student Name: {self.get_name()}, Age: {self.get_age()}, ID: {self.__student_id}")


# Child class: Teacher inherits from Person
class Teacher(Person):
    """
    Represents a teacher with a subject they teach.
    Demonstrates inheritance and method overriding.
    """
    def __init__(self, name, age, subject):
        super().__init__(name, age)
        self.__subject = subject

    # Getter for subject
    def get_subject(self):
        return self.__subject

    # Setter for subject
    def set_subject(self, subject):
        self.__subject = subject

    # Overriding display_info method
    def display_info(self):
        print(f"Teacher Name: {self.get_name()}, Age: {self.get_age()}, Teaches: {self.__subject}")


# ---------------------------
# Create objects and demonstrate functionality
# ---------------------------

# Create a Student object
student1 = Student("Alice", 20, "S123")

# Create a Teacher object
teacher1 = Teacher("Mr. John", 35, "Mathematics")

# Display their information
student1.display_info()
teacher1.display_info()

# Demonstrate encapsulation: updating age through setter
student1.set_age(21)
print(f"Updated student age: {student1.get_age()}")

# Demonstrate encapsulation: updating student ID
student1.set_student_id("S124")
print(f"Updated student ID: {student1.get_student_id()}")

# Demonstrate encapsulation: updating teacher subject
teacher1.set_subject("Physics")
print(f"Updated teacher subject: {teacher1.get_subject()}")
