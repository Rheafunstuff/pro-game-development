class Human():
    def __init__(self, first_name, surname, age, gender, hair_colour, eye_colour):
        self.first_name = first_name
        self.surname = surname
        self.age = age
        self.gender = gender
        self.hair_colour = hair_colour
        self.eye_colour = eye_colour

    def basic_details(self):
        print(self.first_name, self.surname, self.age, self.gender, self.hair_colour, self.eye_colour)

class Employee(Human):
    def __init__(self, first_name, surname, age, gender, hair_colour, eye_colour, job, department, manager, collegues, salary):
        #using super function to use the parent class functionalities
        super().__init__( first_name, surname, age, gender, hair_colour, eye_colour)
        self.job = job
        self.department = department
        self.manager = manager
        self.collegues = collegues
        self.salary = salary
   
    def display_details(self):
        super().basic_details()
        print(f"Hello, my job is a {self.job} and the department I work in is the {self.department}. I have a manager called {self.manager} and my collegues are named {self.collegues}. My weekly salary is {self.salary}.")
   
   
    def update_salary(self):
            updated_salary = input(f"Enter the new salary ")
            self.salary = updated_salary
            print("Salary updated successfully")
              


p1 = Human("Emma", "Smith", 62, "female", "hazel", "green")

p1.basic_details()
print("-" * 50)

e1 = Employee("Katrina", "Kimberly", 38, "female", "brown", "green", "teacher", "school department", "Asha Verma", ["Jaqueline", "Sarah", "Michael", "Nishi"], "124")
e1.display_details()
e1.update_salary
    
e1 = 