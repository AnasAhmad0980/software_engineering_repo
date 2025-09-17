class Student:

    def __init__(self, name , marks):
        self.name = name
        self.marks = marks

    def average(self):
        total = 0
        for i in self.marks:
            total += i
        return (total/3)
        
    def get_info(self):
        print("My name is ", self.name)
        print("My average marks is ", self.average())

student1 = Student("Anas Ahmad", [90,95,98])
student1.get_info()