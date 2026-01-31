
print("Demonstration of Procedural ")
def add(no1,no2):
    ans = no1+no2
    return ans

def sub(no1,no2):
    ans = no1-no2
    return ans

def main():
    print("Enter first number ")
    no1 = int(input())

    print("Enter Second number ")
    no2 = int(input())

    ret = add(no1,no2)

    print("Addition is : ",ret)

    ret = sub(no1,no2)

    print("Subtraction is : ",ret)


if __name__ == "__main__":
    main()



