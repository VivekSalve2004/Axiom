
def Even(n):
    print("List of even no : ")
    x=2
    for i in range(n):
            print(x)
            x = x+2

def Odd(n):
      print("List of even no : ")
      x=1
      for i in range(n):
            print(x)
            x=x+2   

def main():
    n = int(input("Enter a number to display Even and Odd numbers -> "))
    Even(n)
    Odd(n)

if __name__ == "__main__":
    main()


