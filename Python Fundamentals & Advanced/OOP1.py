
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

obj1 = demo(5,10)

obj2 = demo(15,20)

print("Value of no1 from obj1 : ",obj1.no1)
print("Value of no2 from obj1 : ",obj1.no2)

print("Value of no1 from obj2 : ",obj2.no1)
print("Value of no2 from obj2 : ",obj2.no2)


print("Value of data1 : ",demo.data1)
print("Value of data2 : ",demo.data2)

obj1.display()
obj2.display()

