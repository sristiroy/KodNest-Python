#1.Single Inheritance

#Base Class
class  Vehicle:
    def start(self):
        print("The vehice is starting.")
#Sub Class
class Car(Vehicle):
    def honk(self):
        print("The car is honking.Beep beep!")
#Creating Instance
car1 = Car()
car1.start()
car1.honk()

#2.Multiple Inheritance
#Base Class1
class Electric:
    def charge(self):
        print("The vehicle is charging.")
#Base Class2
class Engine:
    def fuel(self):
        print("The vehicle is refueling.")

#Subclass inheriting from both
class HybridCar(Electric, Engine):
    def drive(self):
        print("The hybrid car is driving.")

#Creating Instance
hybrid_car = HybridCar()
hybrid_car.charge()
hybrid_car.fuel()
hybrid_car.drive()

#3. Multilevel Inheritence
#Base Class
class Vehicle:
    def start(self):
        print("The vehicle is starting.")

#Intermediate Class
class Car(Vehicle):
    def honk(self):
        print("The car is honking. Beep beep!")

#Suclass
class ElectricCar(Car):
    def charge(self):
        print("The electric car is charging.")

#Creating Instance
electric_car = ElectricCar()
electric_car.start()
electric_car.honk()
electric_car.charge()

#4. Hierarchial Inheritance
#Base Class
class Appliance:
    def plug_in(self):
        print("The appliance is plugged in.")
#subclass1
class WashingMachine(Appliance):
    def wash_clothes(self):
        print("The washing machine is washing clothes.")
#Subclass2
class Refrigerator(Appliance):
    def cool_food(self):
        print("The refrigerator is cooling food.")

#Creating Instances
washer = WashingMachine()
fridge = Refrigerator()

washer.plug_in()
washer.wash_clothes()


fridge.plug_in()
fridge.cool_food()


#5.Hybrid Inheritance

#Base Class
class Vehicle:
    def start(self):
        print("The vehicle is starting.")

#Subclass1
class Car(Vehicle):
    def honk(self):
        print("The car is honking Beep.")
#Subclass3
class ElectricCar(Car, Electric):
    def drive(self):
        print("The electric car is driving silently.")

electric_car = ElectricCar()
electric_car.start()
electric_car.honk()
electric_car.charge()
electric_car.drive()