#del keyword: use to delete some objects itself or the proertires of a objects
class hotel:
    def __init__(self,name):
        self.name = name
        
h1 = hotel("TKR")
print(h1.name)
del h1.name
print(h1.name)

class bank_account:
    def __init__(self, name,password,amount):
        self.name = name
        self.__pas = password
        self.__ammo = amount
b1 = bank_account("Ahmad",123534,657000) 
print(b1.name)
print(b1.__pas)
print(b1.__pas)



        
        
        

