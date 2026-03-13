"""""""""
username = input("enter user: ")

while username == "":
    print("you did not enter your username")
    username = input("please enter your username: ")
print(f"welcome {username}") """

""""
for x in range(1, 10):
    print(x, end=" ")
"""


'''user = input("add people on list: ")
people = ["james", 'Dilan', "ading", "jennard", "jules"]


people.append("jissabell")
people.append("kylers")
people.append("wax")

people.append(user)'''

'''index = 0 
while index < len(people):
    print(f"people: {people[index]}")
    index += 1 '''
    
'''for x in people:
    print(f"people: {x}")'''
    
'''for index in range( 3, len(people)):
    if index == 6:
        break
    else:
        print(f"people: {people[index]}")'''
        
'''def ages():
    age = input("enter age: ")
    print(f"hello {age}")
    
ages()'''

'''def addTwoValues(Nunone, Ntwo):
    sum = Nunone + Ntwo 
    print(f"sum of two numbers is {sum}")
    
addTwoValues(33, 34)'''

'''def info(Name, age, Country):
    print(f"Hi {Name}, I also live in {Country}, but since your just {age} you must be new, WELCOME!!")
    
info("james", 32, "MOA")'''

class Student:
    
    student_gpa = 0 
    student_count = 0
    
    def __init__(self, name, course, gpa):
        self.name = name 
        self.course = course
        self.gpa = gpa
        Student.student_gpa += gpa
        Student.student_count += 1
        
    def get_info(self):
        print(f"My name is {studentthree.name} and My course is {studentthree.course}")
        
    @staticmethod
    def isCourse_valid(course):
        valid_course = ["BSCS", "BMMA", "BSIS"]
        for valid in valid_course:
            if(valid == course):
                print("this is a valid Course")
                
    @classmethod 
    def get_average_gpa(cls):
        ave_gpa = cls.student_gpa / cls.student_count
        print(f"Average GPA of all students is {ave_gpa}")

studentone = Student("james", "BSCS", 80)
studenttwo = Student("dildan", "BMMA", 85)
studentthree = Student("kyle", "BSIS", 83)

#Student.isCourse_valid(studentone.course)
Student.get_average_gpa()
