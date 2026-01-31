# predefined function
def sub(a,b):           # 0x100
    print(a-b)

def SmartSub(fptr):   #0x200         # fptr function pointer
    def Inner(a,b):     #0x300
        if a < b :
            a,b = b,a       # swap
        fptr(a,b)
    return Inner            # 0x300

sub = SmartSub(sub)     # ******

def main():
    n = int(input("Enter first no : "))
    m = int(input("Enter Second no : "))

    sub(n,m)        # 0x300(1990 , 1992)

if __name__ == "__main__":
    main()



