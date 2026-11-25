class student:
    institute="OneTeam"  #class variable


    def __init__(self,std_name ):     #method
       self.name=std_name   #attribute
    def display_details(self):
        print("Name:",self.name)


obj_1=student("Ashlin")
obj_2=student("Amal")

obj_1.display_details()