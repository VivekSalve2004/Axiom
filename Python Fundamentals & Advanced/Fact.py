
i = 1
fact = 1
def Factorial(no):
    global i
    global fact

    if(no >= 1):
        fact = fact * no
        Factorial(no-1)

    return fact    
        
        
def main():
    print("enter a number : ")
    n = int(input())
    ans = Factorial(n)

    print("Factorial is : ",ans)

if __name__ == "__main__":
    main()