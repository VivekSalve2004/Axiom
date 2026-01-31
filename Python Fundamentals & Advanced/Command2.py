import sys

def Addition(No1,No2):
    ans = No1 + No2
    return ans

def main():
   print("Welcome to application : ",sys.argv[0])

   if(len(sys.argv) != 3):
       print("Invalid no of arguments.")
       print("Please provide 2 numeric arguments to perform addition")
       return
   
   result = Addition(int(sys.argv[1]) , int(sys.argv[2]))
   
   print("Result is : ",result)

if __name__ == "__main__":
    main()




