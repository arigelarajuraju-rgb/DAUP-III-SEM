class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks
    
    def display(self):
        grade = self.grade()
        print(f"Hi, {self.name}. Your marks are: {self.marks}. Grade: {grade}")
    
    def grade(self):
        if self.marks >= 80:
            return "First grade"
        elif self.marks >= 60:
            return "Second grade"
        elif self.marks >= 35:
            return "Third grade"
        else:
            return "Failed"

n = int(input("Enter the number of students: "))
for i in range(n):
    name = input("Enter name: ")
    marks = int(input("Enter marks: "))
    s = Student(name, marks)
    s.display()
