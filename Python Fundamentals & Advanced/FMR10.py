from MarvellousFMR import *

CheckEven = lambda no : no%2 == 0
Increase = lambda no : no+1
add = lambda a,b : a+b

def main():
    # data = [11,14,20,23,18,16,15,20]

    print("Enter no of elements in list : ")
    n = int(input())
    data = []
    for i in range(n):
        x = int(input())
        data.append(x)

    print("Data from input list : ",data)

    FData = list(filterX(CheckEven,data))
    print("Data afte filter activity : ",FData)

    MData = list(mapX(Increase,FData))
    print("Data after map activity : ",MData)

    RData = reduceX(add,MData)
    print("Data after reduce activity is : ",RData)


if __name__ == "__main__":
    main() 