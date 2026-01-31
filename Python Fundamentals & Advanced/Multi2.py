import multiprocessing
import os

def Task1(no):
    print("Executing first task")
    print("PID o task1 : ",os.getpid())
    print("PPID o task1 : ",os.getppid())

def Task2(no):
    print("Executing second task")
    print("PID o task2 : ",os.getpid())
    print("PPID o task2 : ",os.getppid())    

def main():
    print("PID of running process is : ",os.getpid())
    print("PID of parent process i.e. command prompt is : ",os.getppid())

    value = 11
    p1 = multiprocessing.Process(target = Task1, args = (value,))
    p2 = multiprocessing.Process(target = Task2, args = (value,))

    p1.start()
    p2.start()

    p1.join()
    p2.join()

    
if __name__ == "__main__":
    main() 



# PID of running process is :  944
# PID of parent process i.e. command prompt is :  5968
# Executing first task
# PID o task1 :  19188
# PPID o task1 :  944
# Executing second task
# PID o task2 :  29284
# PPID o task2 :  944

















