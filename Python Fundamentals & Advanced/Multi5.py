import multiprocessing
import os
import threading


def Even(n):
    print("PID of even process ",os.getpid())
    print("List of even no : ")
    x=2
    for i in range(n):
            print(x)
            x = x+2

def Odd(n):
      print("PID of odd process ",os.getpid())
      print("List of even no : ")
      x=1
      for i in range(n):
            print(x)
            x=x+2   

def main():
    print("PID of main process ",os.getpid())

    n = int(input("Enter a number to display Even and Odd numbers -> "))

    p1 = multiprocessing.Process(target = Even, args = (n,))
    p2 = multiprocessing.Process(target = Odd, args = (n,))

    p1.start()  # runnable
    p2.start()

    p1.join()
    p2.join()

    print("End of main Process ")

if __name__ == "__main__":
    main()