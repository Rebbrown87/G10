# Define a class called Student
#objects ni individual student
class Student:
    # Constructor function
    def __init__(self, name):
        self.name = name

    # Define a function to display details
    def display(self):
        print("Student Name:", self.name)

# Define another function
def welcome():
    print("Welcome to Python Programming!")

# Create an object of the class
student1 = Student("John")
welcome()
student1.display()


#Class: Student – defines a blueprint.
#Object: student1 – an instance of the Student class.
#Function: welcome() – performs a specific task.
#Method: display() – a function defined inside a class.
#Constructor: __init__() – initializes the object.