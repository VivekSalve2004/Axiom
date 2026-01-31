
def Display(no):

    if(no <= 0):                    # filter
        print("Invalid input...")
        return
    i=0
    while(i < no):
        print("Jay Ganesh...", end=" ")
        i = i + 1


def main():
    Cnt = int(input("Enter frequency : "))
    Display(Cnt)


if __name__ == "__main__":
    main()