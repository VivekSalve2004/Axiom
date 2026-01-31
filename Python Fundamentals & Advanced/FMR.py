import functools  

def EvenChk(no):
    return no%2 == 0

def Inc(no):
    return no+2

def add(a,b):
    return a+b


def main():
    arr = [8,9,5,16,2,4,21,30,11]

    even = list(filter(EvenChk,arr))
    print("Data after filter",even)

    m = list(map(Inc,even))
    print("mapped data : ",m)

    r = functools.reduce(add,m)
    print("Reduced : ",r)


if __name__ == "__main__":
    main()


    