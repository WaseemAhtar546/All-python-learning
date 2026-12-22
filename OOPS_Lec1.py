# #CLASS IN PYTHON
# class Hotel:
#     address  = "peshawar",
#     CEO     = "Ahmad",
#     Hotel_name = "TKR",
# #creating of objects
# h1 = Hotel()
# print(h1.address)
# print(h1.CEO)
# print(h1.Hotel_name)

# class cars:
#     colour = "blu"
#     brand = "BMW"
# car1 = cars()
# #Creating of objects 
# print(car1.brand)
# print(car1.colour)

'''Constructor in class'''
# class Student:
#     def __init__(self,fulname):
#         self.name = fulname
#         print("adding new recrod to Database..")
    
# s1 = Student("karan")
# print(s1.name)

# s2  = Student("Ilyas")
# print(s2.name)


# class Hotel:
#     def __init__(self,name,add,rooms):
#         self.name = name
#         self.add = add
#         self.rooms = rooms
        
# h1 = Hotel("TKR","peshawar",30)
    
    
# print(h1.name)
# print(h1.add)
# print(h1.rooms)

#Simple project in Constructore

class student:
    def __init__(self,name,rol_no,semester,department,marks):
        self.name = name
        self.rol_no = rol_no
        self.semis = semester
        self.depart = department
        self.marks = marks
        
    def check_result(self):
        if self.marks >= 50:
            print(self.name,"pass")
        else:
            print(self.name,"Fail")
            
stu1 = student("Ali",101,3,"SE",78)        
stu2 = student("Ahamd",102,3,"CS",74)        
stu3 = student("Sara",403,3,"CS",84)
        
print(stu1.name, stu1.rol_no, stu1.semis, stu1.marks)
print(stu2.name, stu2.rol_no, stu2.semis, stu2.marks)
print(stu3.name, stu3.rol_no, stu3.semis, stu3.marks)    
stu1.check_result()
stu2.check_result()
stu3.check_result()
    
        

