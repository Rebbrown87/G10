# Define a class
class Rectangle:
    # Constructor
    def __init__(self, length, width):
        self.length = length
        self.width = width

    # Function to calculate area
    def calculate_area(self):
        return self.length * self.width

# Define a function
def welcome():
    print("Rectangle Area Calculator")

welcome()
# Create an object
rect = Rectangle(10, 5)
# Display the calculated area
print("Area =", rect.calculate_area())