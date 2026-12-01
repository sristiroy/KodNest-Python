class Student:
    name = "Rahul"
    age = 22
    marks = 75

    def study(self):
        print(f"{self.name} is studying {self.age} years")

    def play(self):
        print(f"{self.name} is playing {self.age} years")

s1 = Student()

print(s1.name)
print(s1.age)
print(s1.marks)

s1.study()
s1.play()
