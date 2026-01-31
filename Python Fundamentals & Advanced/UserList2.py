
def Addition(Data):
    sum = 0
    for i in Data:
        sum = sum + i
    return sum


def list(l,n):
    if(n <= 0):
        print("Invalid input...")
        return

    for i in range(n):
        x = int(input("Enter value : "))
        l.append(x)



def Display(l):
    for i in range(len(l)):
        print(l[i])
    print("Entered elements are : ",l)

def main():
    n = int(input("Enter no of elements in list "))
    # Arr = list()  object type list creation
    l = []
    list(l,n)    
    Display(l)

    result = Addition(l)

    print("Summation of all elements is : ",result)


if __name__ == "__main__":
    main()