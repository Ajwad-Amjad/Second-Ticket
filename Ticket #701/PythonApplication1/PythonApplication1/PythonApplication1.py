class Student: 
 
 def __init__(self,name_student:str,ID:int,grades:list[float]): 
  self.name_student = name_student 
  self.ID = ID 
  self.grades = grades 
  
 def GPA(self)->float: 
  return sum(self.grades) / len(self.grades)
 
s1=Student("ajwad",201212,[86,84])
print(s1.GPA())