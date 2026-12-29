#Exampel of Multi_level inheritence

class BMW:
    @staticmethod
    def start():
        print("car is start ..")
        
    @staticmethod
    def stop():
        print("car is stop ..")
class Furtuner(BMW):
    def __init__(self,colour,model,number):
        self.col = colour
        self.model = model
        self.num = number
C1 = Furtuner("White",2020,2354)
print(C1.num)
print(C1.model)
print(C1.col)


class CarType(Furtuner):
    def __init__(self,name):
        self.name = name        
C2 = CarType("Diesel")

print(C2.name)