from functools import reduce

CheckEven = lambda no : no%2 == 0
Increase = lambda no : no+1
add = lambda a,b : a+b

def filterX(Task , Elements):
    result = []
    for no in Elements:
        if(Task(no) == True):
            result.append(no)
    return result        



def main():
    data = [11,14,20,23,18,16,15,20]
    print("Data from input list : ",data)

    FData = list(filterX(CheckEven,data))
    print("Data afte filter activity : ",FData)

    MData = list(map(Increase,FData))
    print("Data after map activity : ",MData)

    RData = reduce(add,MData)
    print("Data after reduce activity is : ",RData)


if __name__ == "__main__":
    main() 