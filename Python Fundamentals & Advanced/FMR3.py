
from functools import reduce

def main():
    # data = [11,14,20,23,18,16,15,20]
    print("Enter no of elements in list : ")
    n = int(input())
    data = []
    for i in range(n):
        x = int(input())
        data.append(x)

    print("Data from input list : ",data)

    FData = list(filter((lambda no : (no%2 == 0)),data))
    print("Data afte filter activity : ",FData)

    MData = list(map((lambda no : no+1),FData))
    print("Data after map activity : ",MData)

    RData = reduce((lambda a,b : a+b),MData)
    print("Data after reduce activity is : ",RData)


if __name__ == "__main__":
    main()  



    