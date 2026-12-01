class Student:
    #class attr - classname or obj ref
    company = "Kodnest Tech"
    #contructor
    def __init__(self, name, age, company):
        #Instance attribute _self orobj ref
        self.name = name
        self.age = age
        #self.company = company
    #Instance method - using self reference, obj ref
    def study(self):
        a = 10 #Local attribute
        print(a)
        print(f"{self.name} is studying")
    
    def getDetails(self):
        print("Name:", self.name)
        print("Age:", self.age)
        print("Company:", self.company)

    def trip(self):
        print(f"{self.name} goes for trip")

s1 = Student("Rahul", 20, "Kodnest")
print(Student.company)
print(s1.company)
print(s1.name)

s1.study()
s1.getDetails()
s1.trip()

print("\n")
s2 = Student("Priya", 22, "Kodnest")
print(s2.name)
s2.study()
s2.getDetails( )
s2.trip()