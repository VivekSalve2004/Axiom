
def Addition(No1 , No2):
    print("Inside Addition function")
    Ans = 0
    Ans = No1 + No2
    return Ans


def main():
    print("Inside main function")

    n = int(input("Enter first no : "))   

    m = int(input("Enter second no : "))

    print("Addition is : ",Addition(n,m))


main()

print("End")






























