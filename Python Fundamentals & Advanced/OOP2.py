

class demo:
    data1 = 11
    data2 = 21

    def __init__(self,a,b):
        print("Inside Constructor")
        self.no1 = a    # instance variable
        self.no2 = b

    def display(self):  # instance method
        print("Value of No1 from display : ",self.no1)
        print("Value of No2 from display : ",self.no2)
        print("Value of No2 from display : ",demo.data1)
        print("Value of No2 from display : ",demo.data2)    

    @classmethod    # decorator
    def Fun(cls):   # class method
        print("Value of data1 from Fun : ",demo.data1)
        print("Value of data2 from Fun : ",demo.data2) 

    @staticmethod
    def Gun():
        print("Inside static method ")

demo.Fun()
demo.Gun()
obj = demo(5,10)
obj.display()
obj.Gun()

