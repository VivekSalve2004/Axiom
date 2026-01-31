print("Demonstration of OOP ")

class Arithematic:
    def __init__(self,val1,val2):   # callback constructor
        self.no1 = val1      # characteristic 
        self.no2 = val2      # characteristic 

    def add(self):          # behaviour
        ans = self.no1 + self.no2
        return ans

    def sub(self):
          ans = self.no1 - self.no2
          return ans  

print("Enter first number ")
no1 = int(input())

print("Enter Second number ")
no2 = int(input())

obj = Arithematic(no1,no2)

ret = obj.add()
print("Addition is : ",ret)

ret = obj.sub()
print("Subtraction is : ",ret)

print(obj.no1)

