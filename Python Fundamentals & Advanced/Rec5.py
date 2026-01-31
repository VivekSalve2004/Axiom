
i = 1
def DisplayR(no):
    global i

    if(no >= 1):
        print(no)
        DisplayR(no-1)
        
        
def main():
    print("enter a number : ")
    n = int(input())
    DisplayR(n)

if __name__ == "__main__":
    main()     