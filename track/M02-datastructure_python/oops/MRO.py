class Father:
    pass
class Mother:
    def money(self):
        print("Mother gives money")
class Child(Father, Mother):
    pass
c = Child()
c.money()
print(Child.mro())