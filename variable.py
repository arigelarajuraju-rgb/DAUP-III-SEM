Python 3.13.5 (tags/v3.13.5:6cb20a2, Jun 11 2025, 16:15:46) [MSC v.1943 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> class Student:
...     def init(self, name, roll_no):
...         # 1. Instance variables created inside constructor using self
...         self.name = name
...         self.roll_no = roll_no
...         print("Inside Constructor:")
...         print("Name:", self.name)
...         print("Roll Number:", self.roll_no)
... 
...     def update_marks(self, marks):
...         # 2. Instance variable created/modified inside instance method using self
...         self.marks = marks
...         print("\nInside Instance Method:")
...         print(f"{self.name}'s Marks Updated to:", self.marks)
... 
... # Creating object of Student
... s1 = Student("Anil", 101)
... # 3. Accessing and modifying instance variables from outside the class using object reference
... print("\nOutside of Class:")
... print("Name (before):", s1.name)
... 
... # Modifying instance variable
... s1.name = "Teja"
... print("Name (after):", s1.name)
... 
... # Calling instance method to add/update marks
... s1.update_marks(85)
... 
... # Accessing newly added instance variable (marks) from outside
