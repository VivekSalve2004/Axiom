import multiprocessing
import os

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

    p1 = multiprocessing.Process(target = Even, args = (n,))
    p2 = multiprocessing.Process(target = Odd, args = (n,))

    p1.start()  # runnable
    p2.start()

    # if not join() main is zombie process and p1 and p2 are orphan process in c & c++

    p1.join()
    p2.join()

    print("End of main Process ")

    # Even(n)
    # Odd(n)

if __name__ == "__main__":
    main()