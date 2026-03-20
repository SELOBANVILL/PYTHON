class AveCal:
    def __init__(self, numbers):
        self.numbers = numbers
        
    def display(self):
        total = 0 
        for num in self.numbers:
            total = total + num
            
        avg = total / len(self.numbers)
        
        print("The average of", end=" ")
        for num in self.numbers:
            print(num, end=" ")
        print("is:", float(avg))
        
        
class Pfilter:
    def __init__(self, people):
        self.people = people 
        
    def display(self, age_limit):
        print("\nPerson with the lower age than", age_limit)
        for person in self.people:
            name = person[0]
            age = person[1]
            
            if age < age_limit:
                print("Name:", name, "Age:", age)
                
                
class ComNum:
    def __init__(self, list_one, list_two):
        self.list_one = list_one
        self.list_two = list_two
        
    def display(self):
        print("\nList one:", self.list_one)
        print("List two:", self.list_two)
        
        print("\nAll same numbers on both Lists:", end=" ")
        
        for num1 in self.list_one:
            for num2 in self.list_two:
                if num1 == num2:
                    print(num1, end=" ")
                    
def Activity():
    
    numbers = [10, 15, 20, 30]
    avg_obj = AveCal(numbers)
    avg_obj.display()
    
    
    people =[
        ("Kurt", 15),
        ("Carl", 23),
        ("JK", 45),
        ("James", 60),
        ("Kelvin", 39),
        ("Haze", 18),
        ("Gaze", 10),
        ("Soap", 20),
        ("Price", 23),
        ("McQueen", 80),
        ("Bascreveil", 50)
    ]
    
    age_input = int(input("\nEnter an age: "))
    person_obj = Pfilter(people)
    person_obj.display(age_input)
    
    
    list_one = [1, 20, 3, 6, 8, 9, 10, 7, 12, 21, 18]
    list_two = [10, 2, 30, 15, 8, 21, 13, 18, 28, 25, 16]
    
    com_obj = ComNum(list_one, list_two)
    com_obj.display()
    
Activity()