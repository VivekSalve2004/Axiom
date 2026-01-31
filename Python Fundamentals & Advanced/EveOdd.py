
def CheckEven(n):
    if n%2 == 0:
        return True
    else:
        return False

EvenOdd = lambda n : (n%2 == 0)

def main():
    n = int(input("Enter a no : "))
    ret = EvenOdd(n)

    if (ret == 1):
        print("Number is even...")
    else:
        print("Odd...")    
    

if __name__ == "__main__":
    main()