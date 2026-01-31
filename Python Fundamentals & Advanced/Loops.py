
def displayF():
    for i in range(1,6):
        print(i,end=" ")


def displayW(n):
    i=0
    while(i <= n):
        print(i)
        i = i + 1


def main():
    displayF()
    displayW(5)


if __name__ == "__main__":
    main()
