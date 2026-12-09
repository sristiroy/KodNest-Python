from abc import abstractmethod, ABC

# Abstract class
class Vehicle(ABC):

    @abstractmethod
    def start(self):
        pass

    @abstractmethod
    def stop(self):
        pass


# Child class
class Car(Vehicle):

    def start(self):
        print("Car starts")
    @abstractmethod
    def stop(self):
        pass
class SportsCar(Car):

    def stop(self):
        print("Bike Stop")

    

# Creating object
v = SportsCar()
v.start()
v.stop()

