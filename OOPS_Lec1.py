'''Abstraction in oop'''
class car:
    def __init__(self):
        self.accel = False
        self.eng = False
        self.remote_key = False
        
    def  start(self):
        self.accel = True
        self.eng = True
        self.remote_key = True
        print("car starting")
C1 = car()
C1.start()







