class Student: 
    def __init__(self,name:str,ID:int,grades:list[float]):
        self.name=name
        self.ID=ID
        self.grades=grades
    def GPA(self): return round(sum(self.grades)/len(self.grades))
       
  
