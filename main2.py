#display student information using methods(function defined inside a class)
class students:
    #_init_method-assign variables to the class
    def __init__(self,name,grade,age):
        #assign the variables to the methods
        self.name=name
        self.grade=grade
        self.age=age
    #method to display student information
    def display(self):
        print(f"Name:{self.name}")
        print(f"Grade:{self.grade}")
        print(f"Age:{self.age}")
#create an object-used to execute all the class methods
ob=students("Peter",10,14)
ob.display()