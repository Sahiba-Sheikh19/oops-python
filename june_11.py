#getterSetter

class Student:
    def __init__(self,name,admisssion_no,cgpa):
        self.name = name
        self.admisssion_no = admisssion_no
        self.__cgpa = cgpa
        
    def get_cgpa(self):
        return self.__cgpa
    def set_cgpa(self,cgpa):
        if cgpa < 0 or cgpa > 10:
            print("Invalid CGPA")
        else:
            self.__cgpa = cgpa
            
sahiba = Student("sahiba", 12345, 9.5)
print(sahiba.get_cgpa())
sahiba.set_cgpa(11)
print(sahiba.get_cgpa())



    
    