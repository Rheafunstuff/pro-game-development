#creating a parent class containing all the common properties and functions
class Human():
    def __init__(self, first_name, surname, age, gender, hair_colour, eye_colour):
        self.first_name = first_name
        self.surname = surname
        self.age = age
        self.gender = gender
        self.hair_colour = hair_colour
        self.eye_colour = eye_colour

    def update_age(self):
        new_age = input(f"Enter the new age ")
        self.age = new_age
        print("Age updated successfully")
     

    def basic_details(self):
        print(self.first_name, self.surname, self.age, self.gender, self.hair_colour, self.eye_colour)

#creating first child class, student
class Student(Human):
    def __init__(self, first_name, surname, age, gender, hair_colour, eye_colour, school, year, head_teacher, subjects, friends):
        #using super function to use the parent class functionalities
        super().__init__( first_name, surname, age, gender, hair_colour, eye_colour)
        self.school = school
        self.year = year
        self.head_teacher = head_teacher
        self.subjects = subjects
        self.friends = friends
    def display_details(self):
        #calling parent class function in child class
        super().basic_details()
        print(f"Hello, I go to {self.school} and i am in year {self.year}. I have a head_teacher who is {self.head_teacher}. I study {self.subjects} and my friends are {self.friends}")

#creating object for parent class 
p1 = Human("Lola", "Smith", 38, "female", "brown", "green")

p1.basic_details()
p1.update_age()
p1.basic_details()
print("-" * 50)

#creating objects for child class
c1 = Student("Katy", "Smith", 12, "female", "brown", "green", "HillTop", 8, "Mrs Nisha", ["Maths", "English", "Science"], ["Elena", "Nikita", "Farah", "Naya"])

c1.display_details()
#calling parent class function update age for child class object
c1.update_age()
c1.display_details()

c2 = Student("elle", "smith", 15, "female", "blonde", "brown", "STMarys", 12, "Mr Tanay", ["History", "Art"], ["Nancy", "Coira", "Ramneek", "Ayari"])

c2.display_details()
c2.update_age()
c2.display_details()
