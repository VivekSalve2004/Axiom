# Type of function arguments
#1 : Positional arguments
#2 : keyword Arguments
#3 : Default arguments
#4 : variable no of arguments


def Info(Name ,Age, Salary):
    print("Name is : ",Name)
    print("Age is : ",Age)
    print("Salary is : ",Salary)


Info("Amit",32,90000)   # positional argument

Info("Pooja",29,70000)

# Info(29,"Sagar",50000)

Info(Age = 31, Salary = 78000, Name = "sagar")   # keyword argument




