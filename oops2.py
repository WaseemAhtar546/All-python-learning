#inheritence
class Car:
    @staticmethod
    def start():
        print("car is start..")
    @staticmethod
    def stop():
        print("car is stop.")
     
class BMWCar(Car):
    def __init__(self,name):
        self.name = name
        
c1 = BMWCar("Foutuner")
c2 = BMWCar("Altus")
print(c1.name)
print(c1.start)