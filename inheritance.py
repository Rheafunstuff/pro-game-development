#creating a parent class containing all the common properties and functions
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
        super().Hum
