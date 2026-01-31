
# predefined function
def sub(a,b):
    print(a-b)

# def SmartSub(fptr):
#     def Inner(a,b):
#         if a < b :
#             a,b = b,a
#         return fptr(a,b)
#     return Inner    


def main():
    n = int(input("Enter first no : "))
    m = int(input("Enter Second no : "))

    sub(n,m)

if __name__ == "__main__":
    main()    