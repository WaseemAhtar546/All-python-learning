#Class Attributes

class Students:
        college_name = "AMC"
        amounts = 850
    
        def __init__(self ,address,roll_no):
            self.add = address
            self.ro_no = roll_no
        
s1 = Students("peshawar",3450)
s2 = Students("Dir", 3456)
        
print(s1.add,s1.ro_no)    
print(s2.add , s2.ro_no)
        
print(Students.college_name)
print(Students.amounts)

#practice Question
class student:
    marks = [70,80,76]
    def __init__(self , name , marks):
        self.name = name
        self.marks = marks
        
    def avg(self):
        sum = 0
        for val in self.marks:
         
            sum += val
        print( self.name, "avg score is",sum/3)
        
s1 = student("Ali",[70,80,76])

s1.avg()
    
        

