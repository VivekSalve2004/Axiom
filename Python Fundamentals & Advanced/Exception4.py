# exception prone code
def main():
    ans = 0

    try:            # exception prone code
        print("Enter first number : ")
        no1 = int(input())

        print("Enter second number : ")
        no2 = int(input())  #

        ans = no1 / no2

    # exception handler code
    except ZeroDivisionError as zobj:
        print("Exception occured ",zobj)  

    except ValueError as vobj:
        print("Exception occured : ",vobj)     

    except Exception as eobj:           # generic exception  always at bottom
        print("Exception occured : ",eobj)    

    # optional
    finally:                # deallocate resources 
        print("Inside finally block ")     

    print("Division is : ",ans)

if __name__ == "__main__":
    main()   