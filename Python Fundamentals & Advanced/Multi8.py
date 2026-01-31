import threading

def Even(n):
    x=2
    for i in range(n):
            print("Even : ",x)
            x = x+2

def Odd(n):
      x=1
      for i in range(n):
            print("Odd : ",x)
            x=x+2   

def main():

    n = int(input("Enter a number -> "))

    p1 = threading.Thread(target = Even, args = (n,)) # , placeholder for remaining parameters
    p2 = threading.Thread(target = Odd, args = (n,))

    p1.start()  # runnable
    p2.start()

    p1.join()   # do not allow execution to proceed below it until p1 gets executed completely
    p2.join()

    print("End of main Process ")

if __name__ == "__main__":
    main()