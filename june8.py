
     
     # creating a class
class Student:

    # constructor
    def __init__(self, name, height):
        self.name = name
        self.height = height

    # method
    def display(self):
        print("Name:", self.name)
        print("Height:", self.height)


# creating an object
student1 = Student("sahiba", 5.6)

# calling the method
student1.display()


        
        
    
    