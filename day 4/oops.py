class student: 
    def __init__(self,name,age,mark):
         self.name =name
         self.age=age
         self.mark=mark
    def get_details(self):
         print('the student name is',self.name,'mark',self.mark)
     
s1=student('maenajaa',18,400)
s2=student('prince',19,500)
s1.get_details()
s2.get_details()