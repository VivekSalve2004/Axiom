def calc(No1 , No2):
    def Addition(x,y):
        return x+y
    def Subtraction(x,y):
        return x-y
    ans1 = Addition(No1,No2)
    ans2 = Subtraction(No1,No2)
    return ans1,ans2

n = int(input("Enter first no : "))  

m = int(input("Enter second no : "))    

a,b = calc(n,m)

print("Addition is : ",a)
print("Subtraction is : ",b)
































