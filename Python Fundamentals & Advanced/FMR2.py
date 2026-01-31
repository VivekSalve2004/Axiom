from functools import reduce

# def CheckEven(no):
#     return no % 2 == 0

# def increase(no):
#     return no+1

# def add(a,b):
#     return a+b

# CheckEven = lambda no : (no%2 == 0)

def main():
    data = [11,14,20,23,18,16,15,20]
    print("Data from input list : ",data)

    FData = list(filter((lambda no : (no%2 == 0)),data))
    print("Data afte filter activity : ",FData)

    MData = list(map((lambda no : no+1),FData))
    print("Data after map activity : ",MData)

    RData = reduce((lambda a,b : a+b),MData)
    print("Data after reduce activity is : ",RData)


if __name__ == "__main__":
    main()  
    