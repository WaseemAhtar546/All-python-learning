class student:
    college_name = "AMC"
    def __init__(self,name,Teacher,address,marks):
        self.name = name
        self.Teach = Teacher
        self.add  = address
        self.marks = marks
    
    def welcome(self):
        print("weclome to college:",self.Teach)
    



    def get_marks(self):
        print("your are obtain :",self.marks,self.name)
s1 = student("Ali","Amin","Dir",79)

s1.get_marks()
s1.welcome()





